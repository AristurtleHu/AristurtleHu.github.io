---
title: 'Two-Phone Photo Sync with FolderSync and OneDrive'
date: 2026-11-28
permalink: /posts/Two-Phone-Photo-Sync-with-FolderSync/
categories: [Blog]
tags:
  - Android
  - FolderSync
  - OneDrive
  - Photo Sync
---

How to keep the camera roll of two Android phones in sync using OneDrive as the hub and FolderSync as the two-way sync engine.

OneDrive's camera upload only backs up. It uploads photos from a phone to the cloud, but it does not mirror changes back to another phone: deleting a photo on phone A leaves it on phone B, and there is no real-time "three-device" sync between two phones and OneDrive. FolderSync solves that by treating OneDrive as a normal folder pair with two-way sync and deletion propagation.

## The Problem with OneDrive Camera Upload

- **Upload only**: OneDrive uploads new photos from each phone but never pushes photos from cloud to Gallery or removes photos that were deleted elsewhere.
- **No deletion propagation**: delete a photo on phone A and phone B still has it; delete it on phone B and phone A still has it.
- **Two phones, one cloud**: both phones upload to the same area, but the local libraries stay independent; you end up with duplicates and stale copies.

What we actually want is a shared photo folder: a photo added or deleted on either phone appears (or disappears) on the other phone after a sync.

## Why FolderSync

[FolderSync](https://foldersync.io/) is an Android folder-sync app that supports OneDrive (personal and business), SMB, WebDAV, FTP, Google Drive, and more. Its useful features here:

- **Folder pairs** between a local folder and a cloud folder
- **Two-way sync** with **sync deletions** (delete on one side propagates to the other)
- Scheduled or "instant" sync for local changes
- Filters, Wi-Fi-only, charging-only, and conflict handling

The idea: create one folder pair on each phone, pointing local `DCIM/Camera` at the *same* OneDrive folder (for example `OneDrive/PhotoSync/Camera`), and let FolderSync merge everything.

## Step-by-Step Setup

### 1. Prepare the folder structure

Create a dedicated folder in OneDrive, e.g. `PhotoSync/Camera`. Do not use the OneDrive Camera Upload folder as the sync target; keep the sync folder separate from the automatic backup so the two mechanisms do not fight each other.

On both phones:

- Install FolderSync.
- Grant storage access. On Android 11+ you will likely need to grant folder access through the Storage Access Framework (SAF) prompt for `DCIM/Camera`.
- Disable battery optimization for FolderSync and allow autostart (OEM phones such as MIUI/HyperOS/ColorOS often kill background sync otherwise).

### 2. First run: merge first, enable deletions last

This is the most important part. **Do not enable two-way sync + deletions on the first run.** An empty or half-populated phone can otherwise look like "all these photos were deleted" and wipe the cloud copy.

There are three phases, and the middle one is easy to skip by mistake:

**Phase 1 — upload both phones to the cloud (upload-only, no deletions)**

1. On phone A, create the folder pair with sync type **To remote folder** (upload only), and turn **sync deletions off**.
2. Run it until all photos from phone A are uploaded to `OneDrive/PhotoSync/Camera`.
3. Install FolderSync on phone B and repeat with **To remote folder** and deletions off, uploading phone B's photos into the *same* cloud folder.
4. Verify the cloud folder: photo counts should roughly match the union of both phones, and spot-check a few recent files.

At this point the **cloud** has A ∪ B, but **phone A still only has A's photos and phone B only has B's**. Do not turn on deletions yet — that is the trap.

**Phase 2 — make both phones converge to the union (two-way, deletions still OFF)**

5. Change both folder pairs to **Two-way** sync, but keep **sync deletions off**.
6. Run a manual sync on phone A: it downloads the photos that only exist in the cloud (B's photos), without deleting anything. Then run a manual sync on phone B so it downloads A's photos.
7. Check both phones: each should now contain the full union (A ∪ B), and the cloud should be unchanged. Keep **skip identical files** enabled and set conflict handling to keep both/rename when the two phones produce the same filename with different content.

**Phase 3 — enable deletion propagation only when all three copies are equal**

8. Only now enable **sync deletions** (delete propagation) on both phones.
9. Make one test change (delete a throwaway photo on phone A, wait for sync), and confirm it disappears from the cloud and phone B as expected.

Why the extra phase matters: with deletion propagation on, the sync no longer just asks "what is missing?" — a file that is missing on one side can be treated as a deletion and removed from the other side. If you enable deletions while phone A has not yet downloaded B's photos, A's "missing" B files are indistinguishable from deletions, and the cloud copy of B's photos is at risk. Converge every device first, then turn deletions on.

If you want an extra safety margin, make a local backup or copy of the OneDrive folder before flipping on deletions, and keep OneDrive's recycle bin available (by default deletions stay recoverable for 30 days).

### 3. Choose a sync cadence

FolderSync is not a real-time bidirectional transport; "instant sync" watches local folder changes, while changes made on the other phone/cloud are picked up on the next scheduled sync. A practical setup:

- Scheduled sync every 15–60 minutes while on Wi-Fi (and optionally only while charging)
- Instant sync enabled for local camera changes if you want new photos uploaded immediately
- Keep sync restricted to Wi-Fi to avoid burning mobile data on large videos

Reality check: deleting a photo on phone A reaches phone B on phone B's next sync, not instantly.

### 4. What to exclude

Camera folders tend to collect junk:

- Thumbnail/cache folders such as `.thumbnails`
- Android `.trashed` / pending files left by gallery apps
- Hidden temp files created during capture

Add include/exclude filters so FolderSync only moves real photos/videos. This also avoids repeated churn and file-not-found errors during uploads.

## Deletion Safety Rules

Deletion propagation is powerful and easy to get wrong:

- **Never clear `DCIM/Camera`, uninstall FolderSync, or restore a fresh phone with deletion sync enabled.** A missing local file is indistinguishable from a deleted file, so the next sync can delete the cloud copy and the other phone's copy too.
- **Pause the folder pair** (or turn off sync deletions) before moving, wiping, or resetting a phone, and let it re-sync in upload-only mode first.
- **Avoid overlapping folder pairs** (for example syncing `DCIM` and `DCIM/Camera` separately). Nested pairs can cause loops and unexpected deletions.
- **Watch duplicate names**: two phones can generate colliding filenames (`IMG_2025...`). Keep "skip identical files" on and use rename/keep-both on conflict rather than overwrite.
- **Test with a dummy folder first**: create two small test folders with a few files and confirm that create, edit, rename, and delete propagate as expected before pointing it at your real camera roll.

## Result

After the initial merge, both phones share one photo library: new photos taken on either phone show up on the other after the next sync, and deleting a photo on either phone removes it from the cloud and the other phone too. The cloud copy stays as the common hub, and OneDrive's recycle bin catches mistakes. The same approach also works with a PC if you add a FolderSync pair or sync the OneDrive folder to the desktop.
