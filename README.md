# Stop ALT Blocking Inputs for ManiaPlanet 4

**Plugin by [XertroV](https://github.com/XertroV).** This repository is an unofficial slopMarket mirror. The [official Openplanet listing](https://openplanet.dev/plugin/stop-alt-blocking-inputs) and [original source](https://github.com/XertroV/tm2-stop-alt-blocking-inputs/tree/cc34fdb7b03f38d859986f28451e2ea2cdb0bd42) are maintained separately.

Holding Alt while driving can interrupt your inputs. Turn on **Patch: Stop ALT blocking inputs** in the Openplanet Plugins menu to keep driving. To enable it on every launch, turn on **Activate patch on game start** in the plugin settings.

Use Openplanet 1.26.0 or newer in ManiaPlanet 4. Install one copy through Openplanet or slopMarket. If you already have the official plugin, keep it. This native patch depends on the game build. ShootMania is untested.

## Verify the mirror

The v0.1.0 release carries the original Openplanet file, including its signature manifest and site ID 513. The source snapshot under [upstream](upstream/) preserves XertroV's scripts, source manifest and project README. The official download adds its site ID to the source manifest. The README embedded in the archive contains an older project link. Use the source link above.

Run `python verify.py` with Python 3.11 or newer to fetch the official file and verify its SHA-256, metadata, license and all three scripts. The verifier writes an identical copy only after those checks pass. To compare an existing download offline, run `python verify.py stop-alt-blocking-inputs.op`. A changed release fails verification.

`stop-alt-blocking-inputs.op` - 3,648 bytes

`240137aeb11481c66e408f64134a85db4e6d30e3c8997ef7b761b91311fdc633`

The plugin is released under [the Unlicense](LICENSE). No plugin code was changed for this mirror.
