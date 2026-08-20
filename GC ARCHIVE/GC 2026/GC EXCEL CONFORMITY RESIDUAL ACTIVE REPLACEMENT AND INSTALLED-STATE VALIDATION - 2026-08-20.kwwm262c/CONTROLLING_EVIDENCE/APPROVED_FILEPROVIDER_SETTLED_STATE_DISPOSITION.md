# Approved FileProvider Settled-State Disposition

Date: August 20, 2026

The owner approved the following disposition in the controlling Codex task by stating, “I approve this disposition.”

The fresh continuation accepts the post-FileProvider settled order-27 state established by the preceding read-only attribution audit. Order 27 has one carried-forward successful same-inode active replacement, zero active writes in this campaign, and zero rollbacks in this campaign. A second active installation is prohibited.

The settled active order-27 workbook has SHA-256 `97ab75d087f67a3ec07e4425a6a11c108307485705eba822a9ec0f874cd07d2b`, byte count `9793`, device `16777229`, inode `60214571`, mode `100644`, UID `501`, GID `20`, BSD flags `64`, atime_ns `1787247693797368411`, mtime_ns `1786322271996725598`, ctime_ns `1787254292770995776`, and birthtime_ns `1783571741670374400`. Its complete settled xattr map is:

```json
{
  "com.apple.lastuseddate#PS": "kgR5agAAAAC4BqU3AAAAAA==",
  "com.apple.provenance": "AQIAgB7PLMtd8pg=",
  "com.apple.quarantine": "MDA4MzswMDAwMDAwMDs7"
}
```

The three exact settled ancestor-directory mtimes are `1787254291000000000` for `GC TEXT FILES`, `GC TEXT FILES/GC GPT-5.6`, and `GC TEXT FILES/GC GPT-5.6/GC AI`.

For each remaining active replacement, the controller must perform a 45-second post-write FileProvider observation window with at least the final 15 seconds stable. During that transaction and settling window, only an operating-system-managed `com.apple.decmpfs` transition, the destination file ctime, and modification times of the exact destination ancestor directories may transition. The destination path, device, inode, regular and nonsymbolic status, mode, UID, GID, BSD flags, pre-installation modification time, birthtime, every non-`com.apple.decmpfs` xattr, treatment hash, and treatment byte count must remain exact. Every complete before-and-after xattr map and `com.apple.decmpfs` value must be recorded.

Any active byte deviation, inode or path-set change, non-`com.apple.decmpfs` xattr change, later post-settlement transition, treatment-metadata leakage, or other metadata change is a mandatory stop without retry. No filesystem flag, xattr, ownership, permission, or metadata-normalization operation is authorized.
