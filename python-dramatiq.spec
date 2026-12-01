Name:		python-dramatiq
Version:	2.2.0
Release:	1
Summary:	Background Processing for Python 3.
License:	LGPL-3.0-or-later
Group:		Development/Python
URL:		https://dramatiq.io/
Source0:	dramatiq-2.2.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Background Processing for Python 3.

%prep
%setup -q -n dramatiq-2.2.0

%files
%license COPYING COPYING.LESSER
%doc README.md
%{python_sitelib}/dramatiq
%{python_sitelib}/dramatiq-2.2.0.dist-info
%{_bindir}/dramatiq
%{_bindir}/dramatiq-gevent
