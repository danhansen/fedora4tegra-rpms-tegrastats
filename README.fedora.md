# tegrastats for Fedora on Jetson Xavier

This package supplies NVIDIA's unchanged R36.5.2 ARM64 executable at
`/usr/bin/tegrastats`. It is proprietary software, not an upstream Fedora
package. The original package and executable SHA256 checksums are verified
during RPM construction, and the NVIDIA license is installed with the RPM.
No Debian package hooks are executed. Review the license and build-service
policy before redistributing the binary/SRPM; do not upload vendor payloads to
Git or assume they are eligible for Fedora infrastructure/COPR.

Run interactively, for example:

```
sudo tegrastats --interval 1000
```

Stop with Ctrl-C. No service is installed or automatically started. Some device
counters require root and an already-mounted debugfs. This package does not
mount debugfs, change permissions, alter clocks/fan policy, enable devices or
provide fake downstream sysfs paths. Counters missing from the upstream kernel
or using different device paths may be absent or misleading; qualify the
specific readings you intend to use. Packaging is not full L4T telemetry parity.

On AGX Xavier with Host1x ACTMON, the Orin package reports utilization
and frequency for NVENC, NVDEC and VIC. NVENC1 and NVDEC1 report frequency
only. Their load is available in per-mille units via
`/sys/kernel/debug/tegra-host1x/actmon/{nvenc1,nvdec1}/module0/usage`.
If upgrading from R35, reboot or use a fresh private temporary directory
to avoid reusing old paths cached in `/tmp/.tstats.txt`.

The integration target is `make tegrastats-rpm`. It uses an ordinary native
Fedora Mock buildroot with an ARM64 RPM output target; no target binary is run
and no QEMU is needed. Building does not publish or install the resulting RPM.
