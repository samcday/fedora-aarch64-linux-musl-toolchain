%global target aarch64-linux-musl
%global sysroot %{_prefix}/%{target}/sys-root

Name:           aarch64-linux-musl-filesystem
Version:        1
Release:        1%{?dist}
Summary:        Base filesystem layout for the AArch64 musl cross sysroot
License:        MIT
BuildArch:      noarch

%description
This package owns the common filesystem layout used by the
aarch64-linux-musl cross toolchain packages.

%prep

%build

%install
mkdir -p %{buildroot}%{_prefix}/%{target}/bin
mkdir -p %{buildroot}%{sysroot}/lib
mkdir -p %{buildroot}%{sysroot}/usr/include
mkdir -p %{buildroot}%{sysroot}/usr/lib
mkdir -p %{buildroot}%{_rpmconfigdir}/macros.d
cat > %{buildroot}%{_rpmconfigdir}/macros.d/macros.aarch64-linux-musl <<EOF
%%_aarch64_linux_musl_target %{target}
%%_aarch64_linux_musl_prefix %{_prefix}/%{target}
%%_aarch64_linux_musl_sysroot %{sysroot}
EOF

%files
%dir %{_prefix}/%{target}
%dir %{_prefix}/%{target}/bin
%dir %{sysroot}
%dir %{sysroot}/lib
%dir %{sysroot}/usr
%dir %{sysroot}/usr/include
%dir %{sysroot}/usr/lib
%{_rpmconfigdir}/macros.d/macros.aarch64-linux-musl

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 1-1
- Initial package
