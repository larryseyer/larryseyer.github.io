# Video Effects screenshot gallery

`build_gallery.py` rebuilds only the Screenshots section of `pages/projects/larry-seyer-video-effects.html`
(between the `<!-- Screenshots Section -->` and `<!-- Tutorials Section -->` comments) from `manifest.json`.
Images are in `images/projects/larry-seyer-video-effects-shots/` and are used as supplied (no re-encoding).

    python3 tools/vfx-gallery/build_gallery.py          # rewrite the section
    python3 tools/vfx-gallery/build_gallery.py --check  # exit 1 if the page differs from the generator output

The script stops if a file is missing, the group or featured order changes, a group count is off, or a caption or alt
contains a banned name. Captions and alt text come straight from the manifest; apostrophes become `&rsquo;`.
