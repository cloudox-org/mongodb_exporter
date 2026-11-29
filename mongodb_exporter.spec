%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: mongodb_exporter
Version: 0.55.0
Release: 2%{?dist}
Summary: Prometheus exporter for MongoDB metrics
License: ASL 2.0
URL:     https://github.com/percona/mongodb_exporter

Source0: https://github.com/percona/mongodb_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
A Prometheus exporter for MongoDB including sharding, replication and storage engines

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.55.0-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.55.0-1
- Update to 0.55.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- 0.55.0: New Percona Backup for MongoDB (PBM) metrics for restores, PITR, agent
  versions and failed backups; existing PBM metrics unchanged #1418
- 0.55.0: New restore and PITR metrics need find on admin.pbmRestores and
  admin.pbmPITRChunks; without it they are missing and a warning is logged #1418
- 0.55.0: Binary is about half the size; PBM collector now uses the MongoDB driver #1418
- 0.55.0: On an arbiter of MongoDB 8.1+, a failed buildInfo is logged at debug level #1378
- 0.55.0: Security: golang.org/x/net v0.62.0 (CVE-2026-78661) #1413; go-jose/v4
  (CVE-2026-116587) is no longer a dependency #1406 #1418
- 0.54.0: MongoDB 8.3 and 9.0 latency/queue histograms are now exported as histograms
  (one series per bucket) instead of causing scrape errors #1356 #1383
- 0.54.0: Behaviour change: these series are only exported with
  --collector.diagnosticdata-histograms
- 0.54.0: Docker images are multi-arch; -amd64/-arm64v8 tags no longer published #1358
- 0.54.0: MongoDB URI credentials are redacted before logging #1347
- 0.54.0: Security: built with Go 1.27.2 (CVE-2026-78667, CVE-2026-39821) and
  golang.org/x/net 0.60.0 (CVE-2026-78669) #1351 #1387; golang.org/x/mod 0.40.0
  (CVE-2026-56864, CVE-2026-56865) #1352
- Dependency and CI updates
* Fri Sep 04 2026 Ivan Garcia <igarcia@cloudox.org> - 0.53.0-1
- Bump version to 0.53.0
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 0.52.0-1
- Bump version to 0.52.0
* Mon Apr 13 2026 Ivan Garcia <igarcia@cloudox.org> - 0.50.0-1
- Bump version to 0.50.0
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 0.49.0-1
- Initial packaging for the 0.49.0 branch
