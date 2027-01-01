# Decisions

## 1. Never overwrite a file silently

**Status:** accepted

**Context:** Desktop and Downloads can hold different images with the same name, such as Screenshot.png.

**Choice:** when two files want the same destination, move neither until the user resolves it.

**Rejected:** newest wins. A timestamp cannot tell us which file matters to the user.

**Revisit if:** the destination keeps versions, so a replaced file can always be recovered.
