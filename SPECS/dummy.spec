Name: dummy
Version: 1.0.0
Release: 1%{?dist}
Summary: A dummy package
License: MIT

%description
A dummy package for testing purposes.

%prep
# Nothing to prep

%build
echo "Simulating a long build..."
sleep 60

%install
mkdir -p %{buildroot}/%{_docdir}/%{name}
touch %{buildroot}/%{_docdir}/%{name}/empty

%files
%{_docdir}/%{name}/empty

%changelog
* Fri Feb 20 2026 Gaëtan Lehmann <gaetan.lehmann@vates.tech> - 1.0.0-1
- Initial stripped down version
