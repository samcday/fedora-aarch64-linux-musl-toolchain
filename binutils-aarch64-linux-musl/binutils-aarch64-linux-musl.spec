%global target aarch64-linux-musl
%global base_target aarch64-linux-gnu

Name:           binutils-aarch64-linux-musl
Version:        2.46
Release:        2%{?dist}
Summary:        AArch64 musl cross binutils compatibility links
License:        MIT
BuildArch:      noarch

Requires:       aarch64-linux-musl-filesystem
Requires:       binutils-%{base_target}

%description
This package provides aarch64-linux-musl-prefixed binutils entry points
as compatibility links to Fedora's aarch64-linux-gnu binutils. The ELF
machine target is the same; the musl distinction is handled by the GCC
wrapper and sysroot.

%prep

%build

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_prefix}/%{target}/bin

for tool in addr2line ar as c++filt elfedit gprof ld ld.bfd nm objcopy objdump ranlib readelf size strings strip; do
    ln -s %{base_target}-${tool} %{buildroot}%{_bindir}/%{target}-${tool}
done

for tool in ar as ld ld.bfd nm objcopy objdump ranlib readelf strip; do
    ln -s ../../bin/%{target}-${tool} %{buildroot}%{_prefix}/%{target}/bin/${tool}
done

%files
%{_bindir}/%{target}-*
%{_prefix}/%{target}/bin/*

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 2.46-2
- Loosen base binutils dependency for stable Fedora chroots

* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 2.46-1
- Initial package
