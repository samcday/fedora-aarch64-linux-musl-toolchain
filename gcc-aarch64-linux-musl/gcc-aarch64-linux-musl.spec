%global target aarch64-linux-musl
%global base_target aarch64-linux-gnu
%global sysroot %{_prefix}/%{target}/sys-root

Name:           gcc-aarch64-linux-musl
Version:        16.1.1
Release:        3%{?dist}
Summary:        AArch64 musl cross GCC wrapper
License:        MIT
BuildArch:      noarch

Requires:       gcc-%{base_target}
Requires:       binutils-%{target}
Requires:       musl-%{target}

Provides:       %{target}-gcc = %{version}-%{release}

%description
This package provides aarch64-linux-musl-gcc as a musl-aware wrapper
around Fedora's aarch64-linux-gnu-gcc. The wrapper forces GCC's AArch64
musl mode and points the compiler at the aarch64-linux-musl sysroot.

%prep

%build

%install
mkdir -p %{buildroot}%{_bindir}

cat > %{buildroot}%{_bindir}/%{target}-gcc <<'EOF'
#!/bin/sh
target=aarch64-linux-musl
sysroot=/usr/aarch64-linux-musl/sys-root

if [ "$#" -eq 1 ]; then
    case "$1" in
        -dumpmachine)
            printf '%s\n' "$target"
            exit 0
            ;;
        -print-sysroot)
            printf '%s\n' "$sysroot"
            exit 0
            ;;
    esac
fi

case "$(aarch64-linux-gnu-gcc -dumpversion)" in
    1[6-9]*|[2-9][0-9]*) link_libatomic_flag=-fno-link-libatomic ;;
    *) link_libatomic_flag= ;;
esac

exec aarch64-linux-gnu-gcc -mmusl ${link_libatomic_flag:+"$link_libatomic_flag"} --sysroot="$sysroot" "$@"
EOF

cat > %{buildroot}%{_bindir}/%{target}-cpp <<'EOF'
#!/bin/sh
target=aarch64-linux-musl
sysroot=/usr/aarch64-linux-musl/sys-root

if [ "$#" -eq 1 ]; then
    case "$1" in
        -dumpmachine)
            printf '%s\n' "$target"
            exit 0
            ;;
        -print-sysroot)
            printf '%s\n' "$sysroot"
            exit 0
            ;;
    esac
fi

exec aarch64-linux-gnu-cpp -mmusl --sysroot="$sysroot" "$@"
EOF

chmod 0755 %{buildroot}%{_bindir}/%{target}-gcc %{buildroot}%{_bindir}/%{target}-cpp
ln -s %{target}-gcc %{buildroot}%{_bindir}/%{target}-cc

for tool in gcc-ar gcc-nm gcc-ranlib gcov gcov-dump gcov-tool lto-dump; do
    ln -s %{base_target}-${tool} %{buildroot}%{_bindir}/%{target}-${tool}
done

%files
%{_bindir}/%{target}-cc
%{_bindir}/%{target}-cpp
%{_bindir}/%{target}-gcc
%{_bindir}/%{target}-gcc-ar
%{_bindir}/%{target}-gcc-nm
%{_bindir}/%{target}-gcc-ranlib
%{_bindir}/%{target}-gcov
%{_bindir}/%{target}-gcov-dump
%{_bindir}/%{target}-gcov-tool
%{_bindir}/%{target}-lto-dump

%changelog
* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 16.1.1-3
- Only pass -fno-link-libatomic to GCC versions that support it

* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 16.1.1-2
- Loosen base GCC dependency for stable Fedora chroots

* Tue Jun 16 2026 Sam Cday <samcday@fedoraproject.org> - 16.1.1-1
- Initial package
