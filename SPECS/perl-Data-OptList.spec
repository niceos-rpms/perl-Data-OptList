# RU: Опциональные тесты (по умолчанию включены, если зависимости доступны).
# EN: Optional tests (enabled by default if dependencies are available).
%bcond_without perl_Data_OptList_enables_optional_test
# RU: Расширенные тесты (xt/*) — по умолчанию выключены, включать осознанно.
# EN: Extra tests (xt/*) — disabled by default, enable deliberately.
%bcond_with    perl_Data_OptList_enables_extra_test

Name:           perl-Data-OptList
Version:        0.114
Release:        1%{?dist}
Summary:        Parse and validate name/value option pairs
Summary(ru):    Парсинг и валидация пар имя/значение

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Data-OptList
Source0:        https://cpan.metacpan.org/modules/by-module/Data/Data-OptList-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.78
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(List::Util)
BuildRequires:  perl(Params::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(Sub::Install) >= 0.921
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(warnings)

%if %{with perl_Data_OptList_enables_optional_test}
# RU: Опциональные тестовые зависимости.
# EN: Optional test dependencies.
BuildRequires:  perl(CPAN::Meta) >= 2.120900
BuildRequires:  perl(CPAN::Meta::Prereqs)
%endif

%if %{with perl_Data_OptList_enables_extra_test}
# RU: Расширенные тесты (xt/*).
# EN: Extra tests (xt/*).
BuildRequires:  perl(Encode)
BuildRequires:  perl(Test::Pod) >= 1.41
%endif

Requires:       perl(List::Util)
Requires:       perl(Params::Util)
Requires:       perl(Sub::Install) >= 0.921

%description
Data::OptList simplifies handling option lists as "name/value" pairs. When a
name can appear more than once, a hash is not enough and a list of pairs is
commonly used. This module helps normalize and validate such structures.

It assumes any defined scalar is a name and any reference following a name is
its value.

%description -l ru
Data::OptList упрощает работу со списками опций в виде пар “имя/значение”.
Когда одно и то же имя может встречаться несколько раз, хэша уже недостаточно,
и используют список пар. Модуль помогает нормализовать и валидировать такие
структуры.

Он считает, что любой определённый скаляр — это имя, а любая ссылка, следующая
после имени, является его значением.

%prep
%setup -q -n Data-OptList-%{version}

# RU: Исправление shebang в тестах (для корректной упаковки и генераторов).
# EN: Fix shebangs in tests (for correct packaging and generators).
for F in t/*; do
    %{__perl} -MExtUtils::MakeMaker -e "ExtUtils::MM_Unix->fixin(q{$F})"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install
find %{buildroot} -type f -name .packlist -delete

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test
%if %{with perl_Data_OptList_enables_extra_test}
%{__make} test TEST_FILES="$(find xt -name '*.t' -print | sort | tr '\n' ' ')"
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README t/

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.114-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
