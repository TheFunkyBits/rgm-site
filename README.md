# RGM site deployment

The target deployment at `https://thefunkybits.github.io/rgm-site/` contains app intro, the existing
privacy page and explicit minimal local resources. The app packages catalog/Resolve/Profile JSON;
GOG images, automatically loaded Google-hosted video thumbnails and user-initiated YouTube playback
are external runtime references, never website assets.

| To do this                                       | Start here                                                                  |
| ------------------------------------------------ | --------------------------------------------------------------------------- |
| Edit or review site source                       | [Repository agent guide](AGENTS.md), then [offline checks](#offline-checks) |
| Deliver approved source without publishing Pages | [Source Delivery](#source-delivery)                                         |
| Publish or reconcile the reviewed Pages commit   | [Reviewed Publication](#reviewed-publication)                               |
| Format source                                    | [Source Formatting](#source-formatting)                                     |

## Source Delivery

An explicit source delivery request can advance canonical `main` with reviewed fast-forward changes
through `rgm-dev/scripts/git_workspace.py`. Its [generic contract](https://github.com/TheFunkyBits/rgm-dev#git-workspace-delivery)
uses explicit repository/path selections and source-only Git operations, including for a standalone
site checkout. Keep that operation's private controls separate from
the Pages publisher's records. Source push triggers no CI and never dispatches Pages, uses
`RGM_PAGES_TOKEN`, changes readiness markers or authorizes deployment. Do not substitute a
shell push, force update or manual workflow dispatch for either owning route.

## Reviewed Publication

The [static assembler](.github/scripts/assemble_static_pages.py) validates an exact pages-only
allowlist, local links/base paths and absence of remote media/scripts. It stages a reviewed clean
main commit only with tracked `.github/static-pages-cutover.json` contract `rgm-static-pages-v1`.
Check the marker's current state after offline validation and owner readiness. The [Pages workflow](.github/workflows/pages.yml) rechecks canonical
main before upload and deployment. The [site-owned publisher](.github/scripts/static_site_release.py)
provides `begin`, `reconcile` and read-only `inspect`, with durable intent
before push/dispatch and observation of root/privacy. It needs only this standalone checkout;
operator code under `.github` is never served. No new catalog release versions or ordinary tags exist.

Local assembly uses the same CLI on either host and publishes only to an unused canonical sibling
outside the checkout. Windows requires native no-replace rename; Linux requires filesystem support
for `renameat2(RENAME_NOREPLACE)`. If that operation is unavailable, or even an empty destination
appears concurrently, refuse rather than replacing it. Staging is not publication authorization
or delivered-content evidence.

All operations take absolute `--site-root`, `--git` and the full `--site-commit`. Require
authority for the specific Pages action and destination, distinct from source delivery.
One request can cover publication and eligible reconciliation; ask only for missing scope.
Both mutations require `--confirm-site=site-<commit>` as a command guard. Begin also selects
`--site-base`; reconcile retains the original selection. Mutations use private
`RGM_PAGES_TOKEN`, never a command-line credential. Durable controls and the publication lock
live in this checkout's Git directory, not a public receipt. Lost acknowledgements stop for
inspection; reconcile may dispatch once only after observing the original push and only if
no dispatch was attempted. Never reconstruct a selection or replay push/deployment.

Existing Git and retirement anchors remain immutable. Never reuse, redirect or republish retired
URLs or versions. Independently required original source/offer custody and exact-scope external
deletion approval remain separate from site deployment. Neither readiness, tags nor successful
HTTP responses attest bytes or authorize replay/deletion.

## Offline checks

For static-site code, run `python -B -m unittest discover -s .github/tests` from this checkout.
Use the selected Python 3.11+ executable (`python3` if that is its installed name).

Run relevant checks locally without a push; review content, links and diffs for copy changes.
Follow [verification timing](AGENTS.md#verification-timing) for final delivery. Pages is deployed
only by explicit dispatch and is not cross-host test evidence.

## Source Formatting

Use Python 3.11+. The local wrappers use target-owned `config/style.json` and the independent
public developer checkout. Select it with absolute `RGM_DEV_ROOT` or `--dev-root`, or use an
existing local sibling `dev`. The [dev style contract](https://github.com/TheFunkyBits/rgm-dev#style-and-eof)
owns cache, EOF and transaction behavior; setup is explicit and check does not install tools.

```text
python -B .github/scripts/style_setup.py
python -B .github/scripts/style.py apply
python -B .github/scripts/style.py check
```

`.nojekyll` must remain empty. Original/retained material and generated output stay excluded.
Format only authorized edits. Formatting neither uses Gradle nor stages or deploys Pages.
