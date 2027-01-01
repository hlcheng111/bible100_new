# -*- coding: utf-8 -*-
"""
YouTube Channel Watchlist & Lightweight Knowledge-Pack Ingestor
- Checks YouTube channel public RSS feeds without downloading MP4 videos.
- Stores video URL, title, published date, and prepares slots for AI summary & timestamp chapters.
"""

from __future__ import annotations
import argparse
import json
import urllib.request
import xml.etree.ElementTree as ET
from db import init_db
from taxonomy import LCC_CLASSES

YT_RSS_TEMPLATE = "https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
ATOM_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/",
}


def add_channel(channel_id: str, channel_name: str, lcc_class: str = "M", dewey_sub: str = "M100.10", notes: str = "") -> None:
    conn = init_db()
    conn.execute(
        """
        INSERT INTO youtube_watchlist(channel_id, channel_name, lcc_class, dewey_sub, notes)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(channel_id) DO UPDATE SET
            channel_name=excluded.channel_name,
            lcc_class=excluded.lcc_class,
            dewey_sub=excluded.dewey_sub,
            notes=excluded.notes,
            enabled=1
        """,
        (channel_id.strip(), channel_name.strip(), lcc_class, dewey_sub, notes),
    )
    conn.commit()
    conn.close()


def sync_watchlist() -> dict:
    conn = init_db()
    channels = conn.execute(
        "SELECT * FROM youtube_watchlist WHERE enabled = 1"
    ).fetchall()

    total_added = 0
    errors = []

    for ch in channels:
        cid = ch["channel_id"]
        rss_url = YT_RSS_TEMPLATE.format(channel_id=cid)
        try:
            req = urllib.request.Request(rss_url, headers={"User-Agent": "KnowledgeHub/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                xml_data = resp.read()
            root = ET.fromstring(xml_data)
        except Exception as e:
            errors.append(f"{ch['channel_name']} ({cid}): {e}")
            continue

        for entry in root.findall("atom:entry", ATOM_NS):
            vid_el = entry.find("yt:videoId", ATOM_NS)
            title_el = entry.find("atom:title", ATOM_NS)
            link_el = entry.find("atom:link", ATOM_NS)
            pub_el = entry.find("atom:published", ATOM_NS)
            desc_el = entry.find("media:group/media:description", ATOM_NS)

            if vid_el is None or title_el is None:
                continue

            video_id = vid_el.text.strip()
            title = title_el.text.strip()
            url = link_el.attrib.get("href") if link_el is not None else f"https://www.youtube.com/watch?v={video_id}"
            published = pub_el.text[:10] if pub_el is not None and pub_el.text else ""
            desc = (desc_el.text or "").strip()[:2000] if desc_el is not None else ""

            subject = f"{LCC_CLASSES.get(ch['lcc_class'], 'YouTube')} | YouTube: {ch['channel_name']}"
            call_no = f"{ch['dewey_sub']} / VID-YT"

            cur = conn.execute(
                "SELECT id FROM items WHERE storage_id='YOUTUBE' AND rel_path=?",
                (video_id,),
            )
            if cur.fetchone() is None:
                conn.execute(
                    """
                    INSERT INTO items (
                        source_kind, storage_id, rel_path, filename, title, ext,
                        lcc_class, dewey_sub, subject_path, media_code, media_type,
                        call_number, publisher, external_url, summary, transcript_or_text,
                        ai_status
                    ) VALUES (?, 'YOUTUBE', ?, ?, ?, '.yt', ?, ?, ?, 'VID-YT', 'video', ?, ?, ?, ?, ?, 'auto_ruled')
                    """,
                    (
                        "youtube_video", video_id, f"{video_id}.yt", title,
                        ch["lcc_class"], ch["dewey_sub"], subject, call_no,
                        f"{ch['channel_name']} ({published})", url,
                        desc[:240], desc,
                    ),
                )
                total_added += 1

        conn.execute(
            "UPDATE youtube_watchlist SET last_checked_at=datetime('now','localtime') WHERE id=?",
            (ch["id"],),
        )
        conn.commit()

    conn.close()
    return {"channels_checked": len(channels), "added_videos": total_added, "errors": errors}


def update_video_distillation(video_id: str, summary: str, timestamps: list[dict], transcript: str = "") -> None:
    """Attach AI-distilled summary + timestamped chapters (e.g. [{'time':'03:45','sec':225,'topic':'五度圈'}])."""
    conn = init_db()
    conn.execute(
        """
        UPDATE items
        SET summary=?, timestamps_json=?, transcript_or_text=CASE WHEN ?!='' THEN ? ELSE transcript_or_text END,
            ai_status='ai_enriched', updated_at=datetime('now','localtime')
        WHERE storage_id='YOUTUBE' AND rel_path=?
        """,
        (summary, json.dumps(timestamps, ensure_ascii=False), transcript, transcript, video_id),
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync YouTube Watchlist RSS into Knowledge Hub")
    parser.add_argument("--add", nargs=2, metavar=("CHANNEL_ID", "CHANNEL_NAME"), help="Add a channel to watchlist")
    parser.add_argument("--lcc", default="M", help="LCC class for added channel (e.g. M, BV, BS)")
    args = parser.parse_args()

    if args.add:
        add_channel(args.add[0], args.add[1], lcc_class=args.lcc)
        print(f"Added channel {args.add[1]} ({args.add[0]})")

    res = sync_watchlist()
    print(json.dumps(res, ensure_ascii=False, indent=2))
