Summary:	License management tooling for Coherent System and skeleton projects
Summary(pl.UTF-8):	Zarządzanie licencjami dla systemu Coherent i projektów szkieletowych
Name:		python3-coherent.licensed
Version:	0.5.2
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/coherent-licensed/
Source0:	https://files.pythonhosted.org/packages/source/c/coherent-licensed/coherent_licensed-%{version}.tar.gz
# Source0-md5:	5c943470c62e4a7825e783a53816fd18
URL:		https://pypi.org/project/coherent.licensed/
BuildRequires:	python3-build
BuildRequires:	python3-flit_core >= 3.11
BuildRequires:	python3-flit_core < 4
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This library was built for coherent.build
(<https://github.com/coherent-oss/coherent.build/>) and skeleton
projects (<https://blog.jaraco.com/skeleton>) to inject a license file
at build time to reflect the license declared in the License
Expression.

%description -l pl.UTF-8
Ta biblioteka powstała na potrzeby coherent.build
(<https://github.com/coherent-oss/coherent.build/>) oraz projektów
szkieletowych (<https://blog.jaraco.com/skeleton>), aby wstawić w
czasie budowania plik licencji, odzwierciedlający licencję
zadeklarowaną w wyrażeniu License.

%prep
%setup -q -n coherent_licensed-%{version}

%build
%py3_build_pyproject

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
# TODO: namespace package?
%dir %{py3_sitescriptdir}/coherent
%{py3_sitescriptdir}/coherent/licensed
%{py3_sitescriptdir}/coherent_licensed-%{version}.dist-info
