# P0 review · 20 December 2026

## Hero decision

The homepage now uses the [selected mesa artwork](previews/mesa-tech-pair.jpg) from mesa_tech.png, exported to 380 KiB desktop and 172 KiB mobile WebPs. No deployment has been made. The earlier A, B and C proposals below are archived for comparison. Each pair shows the Django homepage in Chrome at 1440 × 900 and 390 × 844, scaled for comparison. Full captures are in previews/. These generated scenes are brand concepts only. Never present them as completed installations or client facilities.

| Direction | Composition | Desktop | Phone |
|---|---|---|---|
| [Current](previews/before-pair.jpg) | Existing mesa | [View](previews/before-1440.jpg) | [View](previews/before-390.jpg) |
| [A · Sandstone Data Centre](previews/A-pair.jpg) | Recommended. The server aisle reads clearly at both sizes, framed by warm stone. | [View](previews/A-1440.jpg) | [View](previews/A-390.jpg) |
| [B · Geological Engineering](previews/B-pair.jpg) | Best hardware detail. The equipment takes precedence over the landscape. | [View](previews/B-1440.jpg) | [View](previews/B-390.jpg) |
| [C · Infrastructure at the Horizon](previews/C-pair.jpg) | Closest to the original silhouette. The wider facility view makes individual server details smaller. | [View](previews/C-1440.jpg) | [View](previews/C-390.jpg) |

The local preview used an isolated template copy, the existing navigation, frosted panel, headline, CTA and responsive rules. The only art changes were a picture source at max-width 48rem, object-position 73% 50% and the desktop light adjustment below to protect text contrast over dark racks. The six optimized WebPs stay outside static collection until approval.

```css
@media (min-width:48.01rem){.hero::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 38% 52% at 32% 50%,rgb(255 249 237 / 64%) 24%, transparent 78%)}}
```

## Verification

- Checked the baseline, A, B, C, Products and Projects for page and header overflow at widths 320, 375, 390, 480, 600, 768, 769, 820, 1024, 1280, 1440, 1536 and 1920. No overflow observed. Confirmed selected desktop and phone source, headline, native scrolling and service control. No service scripts changed.
- Restored the original valley.webp from repository history. Upload tests exercise the configured file URL and the legacy remote URL fallback. Static collection, media delivery, project exclusions, testimonial gating and existing enquiry tests are covered by the Django suite.
- Two local Django processes used the same temporary SQLite and media directories with debug disabled. The first saved a product image. The second fetched the original bytes via the production media route and checked visibility rules. This verifies application behaviour on a retained volume. It does not verify the actual Render service or a remote redeploy.

## Optional single-instance Render setup

[Render persistent disks](https://render.com/docs/disks) retain only mounted paths across restarts and redeploys. Use a paid service with a disk mounted at /var/data. A disk prevents multi-instance scaling and zero-downtime deploys. Shared object storage and a managed database are alternatives for scaled deployments.

```dotenv
DJANGO_DEBUG=False
DJANGO_MEDIA_ROOT=/var/data/media
DJANGO_SQLITE_PATH=/var/data/db.sqlite3
DJANGO_SERVE_LOCAL_MEDIA=True
DJANGO_APPROVED_TESTIMONIAL_IDS=
```

1. Back up the database and uploads. Provision the disk and verify the paths are writable. An empty disk starts with no records or uploaded files. Restore approved data and its matching media tree before switching traffic. Do not ship the development database. Keep any existing managed database configuration separate.
2. Collect static assets at build time. Run migrations for disk-backed SQLite at runtime, before the production server starts, because build and pre-deploy jobs cannot access the disk. Keep backups outside the disk. WhiteNoise handles static assets only.
3. The optional Django route streams only published raster uploads from the showcase and testimonials directories. Leave the switch off for external storage that supplies its own URLs. Avoid public uploads of sensitive material. Existing static copies in the repository are independent of publication flags. Review those before release.
4. On staging, upload a permitted image through admin, verify its URL and record, restart and redeploy the same service, then compare the downloaded bytes and database record. Verify sample and unapproved entries remain absent, unpublished image routes return 404 and the empty Projects view loads the valley. No deployment has been made.
