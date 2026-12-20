# Preserve the checksum-pinned NVIDIA executable byte for byte.
%global debug_package %{nil}
%global _build_id_links none
%global __brp_strip %{nil}
%global __brp_strip_comment_note %{nil}
%global __brp_strip_static_archive %{nil}
%global __brp_strip_lto %{nil}
%global __os_install_post_build_reproducibility %{nil}

Name:           tegrastats
Version:        36.5.2
Release:        1%{?dist}
Summary:        NVIDIA Jetson Xavier resource statistics utility
License:        LicenseRef-NVIDIA-Proprietary
URL:            https://developer.nvidia.com/embedded/jetson-linux
Source0:        https://repo.download.nvidia.com/jetson/t234/pool/main/n/nvidia-l4t-tools/nvidia-l4t-tools_36.5.2-20260716114719_arm64.deb
Source1:        README.fedora.md
ExclusiveArch:  aarch64
BuildRequires:  dpkg
BuildRequires:  binutils
BuildRequires:  coreutils

%description
The unchanged NVIDIA R36.5.2 tegrastats executable repackaged for Xavier. It reports
CPU and memory usage, temperatures, and available Tegra device statistics.
Missing downstream kernel interfaces can make individual counters unavailable;
installation does not establish parity with L4T. No daemon, power policy,
compatibility sysfs links, kernel modifications or Debian scripts are installed.

%prep
echo '0e2cf7edb611818bb45dac5826dc17b99bad3becfb1fbe9286819323f8d685e5  %{SOURCE0}' | sha256sum --check --strict -
%setup -q -c -T
dpkg-deb --extract %{SOURCE0} vendor
cp %{SOURCE1} README.fedora.md

%build
# Repackage only. Never execute the ARM64 payload in the build environment.

%install
install -Dpm0755 vendor/usr/bin/tegrastats %{buildroot}%{_bindir}/tegrastats
install -Dpm0644 vendor/usr/share/doc/nvidia-l4t-tools/copyright \
    %{buildroot}%{_licensedir}/%{name}/NVIDIA-LICENSE

%check
echo 'e1d70b2cecc5ec4ef00025e26ced84e99c3cbb5ce17578ce6a6cf36b6e3cf1d7  %{buildroot}%{_bindir}/tegrastats' | sha256sum --check --strict -
readelf -h %{buildroot}%{_bindir}/tegrastats | grep -q 'Machine:.*AArch64'
cmp vendor/usr/bin/tegrastats %{buildroot}%{_bindir}/tegrastats

%files
%license %{_licensedir}/%{name}/NVIDIA-LICENSE
%doc README.fedora.md
%{_bindir}/tegrastats

%changelog
* Mon Dec 14 2026 Xavier maintainers - 36.5.2-1
- Use the R36 Host1x monitor paths for NVENC, NVDEC and VIC

* Thu Nov 12 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 35.7.0-1
- Repackage verified Xavier R35.7 tegrastats without altering vendor bytes
- Preserve NVIDIA licensing and generate native RPM library dependencies
- Do not install services, policy, or downstream-path compatibility shims
