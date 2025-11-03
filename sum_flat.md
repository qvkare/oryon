Project: oryon
Languages: python

File Tree (sanitized):
- README.md
- __init__.py
- __main__.py
- bundler_engine.py
- cache_utils.py
- command_runner.py
- config_loader.py
- core_analyzer.py
- deps_writer.py
  - containers.md
  - example-oryon.yml
  - oryon-prd.md
- doctor.py
- error_types.py
- exec_runner.py
- fs_utils.py
- git_utils.py
- ignore_rules.py
  - __init__.py
  - base.py
  - cc_adapter.py
  - dotnet_adapter.py
  - go_adapter.py
  - java_adapter.py
  - js_ts_adapter.py
  - python_adapter.py
  - rust_adapter.py
- logging_utils.py
- main.py
- manifest_writer.py
- models.py
- prompt_writer.py
- pyproject.toml
- sbom_spdx_writer.py
- sbom_writer.py
- tooling_info.py
- utils.py

Important Files (snippets):

## docs/oryon-prd.md
```
----Oryon----

Oryon, Evrensel Tek Dosya Derleyici CLI Aracı – Ürün Gereksinimleri ve Tasarım
Detaylı Ürün Gereksinimleri (PRD)
Ürün Tanımı
Bu proje, çok dosyalı kod tabanlarını analiz ederek tek bir çalıştırılabilir dosyaya dönüştüren bir Komut Satırı Aracı (CLI) geliştirmeyi hedefler. Amaç, birden fazla dile ait projelerin (JavaScript/TypeScript, Python, Java, C#, Go vb.) tüm kaynak kodunu ve bağımlılıklarını tek bir dosya içinde derleyip paketleyerek, üretim ortamında hız, güvenlik ve yeniden üretilebilirlik sağlamaktır. Tek dosya konsepti sayesinde uygulamanın kendisi ve tüm bağımlılıkları bu dosya içinde yer alır; çalıştırıldığında bağımlılıklar doğrudan bu paket içinden yüklenir ve dağıtım tek bir birim halinde yapılabilir
stackoverflow.com
imagej.net
. Bu yaklaşım, bir uygulamayı tek parça halinde dağıtma ve kurma imkânı vererek sürümlerin tutarlılığını artırır, versiyon uyumsuzluklarını ortadan kaldırır ve dağıtımı kolaylaştırır
imagej.net
. Araç, açık kaynak olarak geliştirilecek ve geliştiricilerin mevcut derleme/bundling araçlarını tek bir arabirim altında kullanabilmesini sağlayacaktır.
Kullanıcı Profili
Hedef kullanıcı kitlesi, farklı programlama dilleriyle projeler geliştiren ve bunları dağıtıma hazır hale getirmek isteyen yazılım geliştiriciler, DevOps mühendisleri ve sistem yöneticileridir. Özellikle:
Bağımsız geliştiriciler veya küçük ekipler, projelerini herhangi bir ortamda kolayca çalışacak tek bir dosya olarak paketleyip paylaşmak isteyebilir (örn. bir Python aracını .exe’ye dönüştürüp kullanıcıya sunmak).
Kurumsal geliştirme ekipleri, mikroservis veya modüler yapıda çok bileşenli uygulamaları tek bir dağıtılabilir birim halinde derleyerek dağıtmak ve böylece dağıtım sırasında oluşabilecek eksik bağımlılık veya sürüm uyuşmazlığı risklerini azaltmak ister
imagej.net
.
DevOps/SRE ekipleri, CI/CD süreçlerinde bu aracı entegre ederek her dağıtım öncesi tutarlı ve tekrarlanabilir yapılar üretmek, sürüm geri almaları veya ortamlar arası taşıma işlemlerini tek dosya üzerinden yönetmek isteyecektir.
Açık kaynak meraklıları, projelerini tek dosya halinde yayımlayıp kullanıcıların tek bir indirme ile projeyi çalıştırabilmesini sağlamak isteyebilir. Aynı zamanda aracın kendisi de açık kaynak olacağı için topluluktan katkı gelmesi ve farklı diller için desteğin genişlemesi hedeflenmektedir.
Temel Özellikler
Çoklu Dosya Proje Analizi: Kullanıcı, CLI aracını bir proje klasörüne veya doğrudan bir Git depo URL’sine işaret ederek çalıştırır. Araç, projenin tüm dizin yapısını ve dosyalarını tarayarak proje hakkındaki gerekli bilgileri toplar (dosya türleri, bağımlılıklar, giriş noktası vb.). Bu sayede kullanıcı elle dosya seçmek zorunda kalmaz; tüm kod tabanı otomatik analiz edilir
github.com
.
Dilin Tanınması ve Uygun Derleyici Seçimi: Araç, proje analizinden sonra projenin dilini veya dillerini tespit eder. Her popüler dil için entegre edilmiş uygun derleyici veya bundler adaptörleri bulunur. Örneğin: JavaScript/TypeScript için Webpack, Rollup, esbuild veya Bun; Python için PyInstaller; Java için Maven Shade (fat JAR üretimi) veya GraalVM; C# için .NET Publish; Go için native build gibi araçlar kullanılır. Aracın çekirdek motoru, tespit edilen dile göre doğru language adapter modülünü devreye alır. Bu adaptör ilgili derleyici/bundler aracılığıyla tüm kaynakları derlenebilir şekilde tek bir birimde birleştirir.
Tek Dosya Çıktısı Üretimi: Sistem, seçilen adaptör ile projenin tüm kodunu ve bağımlılıklarını içeren optimize edilmiş tek bir dosya çalıştırılabilir çıktı üretir. Bu çıktı, dilin doğasına göre farklı biçimlerde olabilir: Örneğin front-end veya Node.js projeleri için minify edilmiş tek bir .js dosyası, Python projeleri için tüm modülleri ve Python yorumlayıcısını içeren bir .exe dosyası
pyinstaller.org
, Java projeleri için tüm JAR’ları birleştiren fat JAR (uber-JAR) dosyası
imagej.net
, .NET/C# projeleri için tek bir .exe ya da .dll dosyası, Go/C/C++ gibi diller için statik bağlanmış ikili dosya (binary) vb. Tüm bağımlılıkların bu pakete dahil edilmesi sayesinde tek dosyalık uygulama, harici dosyalara ihtiyaç duymadan çalışabilir
stackoverflow.com
. Modern araçlar sayesinde bu yaklaşım performans kaybına yol açmaz ve tek dosyalık uygulamalar trim ve AOT (önceden derleme) teknikleriyle oldukça küçük boyutlu ve hızlı olabilir
stackoverflow.com
.
Projeyi Özetleyen Prompt Oluşturma: Araç, derleme işleminin yanı sıra, projenin yapısını ve içeriğini özetleyen bir metin dökümü (prompt) de üretir. Bu özet, proje dosyalarının hiyerarşisini, her modülün sorumluluğunu ve önemli kod bölümlerini betimleyen yeniden üretilebilir bir tarif gibidir. Amaç, bu çıktıyı hem dokümantasyon amacıyla geliştiriciye sunmak hem de gerekirse bir yapay zeka modeline beslenebilecek bir LLM prompt formatı sağlamaktır. Örneğin Aicontextator aracı benzeri bir şekilde, bütün proje kodunu tek bir metinde birleştirerek yapay zekâya manuel kod kopyalama ihtiyacını ortadan kaldırır
github.com
. Bizim aracımız da proje analizi aşamasında elde ettiği bilgileri kullanarak, dosya içeriklerini veya özetlerini uygun biçimde tek bir metin halinde derleyip sunacaktır. Bu sayede kullanıcı, proje kod tabanını bir bütün olarak gözlemleyebilir veya bir yapay zekâ aracına bu metni vererek kod incelemesi, yeniden yapılanma gibi amaçlar için kullanabilir.
Çapraz Platform ve Entegrasyon: Araç, tüm yaygın işletim sistemlerinde (Windows, Linux, macOS) çalışacak şekilde tasarlanacaktır. Komut satırı arayüzü sayesinde CI/CD hatlarına kolaylıkla entegre edilebilir, betiklerden çağrılabilir. Parametrelerle çıktı dizini, dosya adı, hedef platform gibi seçenekler belirtilebilir (özellikle .NET, Go gibi dillerde farklı işletim sistemi için derleme desteği). Geliştirici isterse belirli dosyaların dahil edilmemesini (exclude) veya özel yapılandırmaları bir ayar dosyasıyla belirtebilir (ör. .bundleignore benzeri bir mekanizma).
Açık Kaynak ve Modüler Yapı: Proje açık kaynak kodlu olacağından, topluluk katkısına açıktır. Yapısı modüler olarak tasarlandığı için yeni bir dil desteği eklemek, var olan adaptörleri geliştirmek mümkün olacaktır. Örneğin yeni bir dil çıkarsa veya Rust, Ruby gibi şu an hedeflenenler dışında bir dili desteklemek istersek, language_adapters kısmına ilgili modül eklenip gerekli derleyici entegre edilebilir. Bu modülerlik sayesinde araç esnek ve genişletilebilir olacak.
Teknik Gereksinimler
Sistem Ortamı: Araç, yüksek seviyede bir dilde (Python veya Rust gibi) geliştirilebilir ancak çıktı üretirken çeşitli derleyici araçlarına ihtiyaç duyacağı için kullanıcı ortamında bazı bağımlılıklar gerekebilir. Örneğin Java projelerini derlemek için JDK, .NET projeleri için .NET SDK, C/C++ için uygun derleyiciler sistemde yüklü olmalıdır. Bazı diller için ise araç içine gömülü derleyiciler kullanılabilir (JavaScript için gömülü bir bundler kütüphanesi gibi). Mümkün olduğunda, örneğin Node.js/TS projeleri için esbuild veya Bun gibi entegre araçlar kullanılarak harici bağımlılık gerektirmeden bundling yapılacaktır
bun.com
. Python için PyInstaller kütüphanesi doğrudan Python içinden çağrılarak kullanılabilir.
Performans ve Bellek: Büyük projelerin işlenmesi CPU ve bellek açısından maliyetli olabileceğinden, aracın yüksek performanslı olması önemlidir. Özellikle çok sayıda dosyası olan Node.js projelerinde bundler işlemi, veya büyük Python kütüphanelerinin taranması esnasında bellek kullanımı optimize edilmelidir. Gerektiğinde geçici dosya kullanımı veya akış (stream) işleme teknikleriyle, tüm dosyaları aynı anda bellekte tutmadan birleştirme yapılabilir. Ayrıca, çok iş parçacıklı (multithreaded) analiz veya derleme ile farklı dosya grupları paralel işlenerek hız kazanılabilir.
Güvenlik: Araç, potansiyel olarak tüm proje kodunu derlediği ve özetlediği için güvenlik önemlidir. Özellikle prompt özetinde gizli anahtarlar veya hassas bilgilerin yer almaması için .gitignore ve olası özel bir .secignore dosyasını dikkate alarak belirli dosyaları hariç tutma imkânı olmalıdır (örn. .env dosyaları, API anahtarları içeren dosyalar özet kapsamına alınmaz). Üretilen çalıştırılabilir dosya içerisinde de gerekmedikçe hassas bilgiler düz metin olarak kalmamalıdır.
Çıktı Boyutu ve Optimizasyon: Tek dosya çıktısı üretmek bazı durumlarda dosya boyutunu büyütebilir (özellikle Python veya .NET gibi runtime içeriyorsa). Bu nedenle araç, mümkünse aşırı derleme (minification), ölü kod temizleme (dead-code elimination), kullanılmayan bağımlılıkların atılması gibi optimizasyonları uygulayacaktır. Örneğin Java/.NET gibi ortamlarda assembly trimming yaparak gereksiz kütüphaneleri çıkarmak veya Python’da sadece kullanılan modülleri dahil etmek gibi yaklaşımlar desteklenmelidir
stackoverflow.com
. Hedef, çıktı boyutunu makul düzeyde tutup hızlı başlangıç süresi sağlamaktır.
Hata Yönetimi ve Geri Bildirim: CLI aracı, kullanıcıya anlaşılır çıktılar ve hata mesajları vermelidir. Derleme sırasında oluşan hatalar (ör. kod derlenemezse, bağımlılık eksikse vs.) kullanıcıya hangi dosyada/ne hata olduğu şeklinde raporlanmalı. Başarılı çalışmada ise çıktı dosyasının konumu, boyutu ve içinde nelerin bulunduğuna dair özet bir bilgi verilebilir. Ayrıca isteğe bağlı yüksek detaylı log veya verbose mod ile, tüm işlem adımlarının dökümü alınabilir ki kullanıcı gerektiğinde süreci takip edebilsin.
Desteklenen Diller
Sistem mümkün olduğunca geniş dil desteği sunacak şekilde tasarlanmıştır. Başlangıçta hedeflenen ve her biri için uygun derleme/bundling yöntemi bulunan diller şunlardır:
JavaScript / TypeScript: Projelerdeki çoklu .js/.ts dosyaları ve bağımlılıkları, araç tarafından tek bir .js dosyasında birleştirilir. Modern bundler araçlarının (Webpack, esbuild, Parcel vb.) fonksiyonelliği entegre edilerek modül bağımlılık grafiği çözülür, gerekli dönüştürmeler (örn. TS->JS, JSX dönüşümü, CSS/asset içe gömme) yapılır ve sonuç tek bir minify edilmiş JavaScript dosyası olur. Bu dosya tarayıcıya sunulabilir veya Node.js ortamında çalıştırılabilir. Örneğin Bun aracı, tek komutla sunucu ve istemci kodunu bir araya getirip tek bir çalıştırılabilir birim oluşturabilmektedir
bun.com
– benzer şekilde bu araç da TS/JS projelerini tamamen kendine yeter tek dosyaya dönüştürecektir.
Python: Python projelerinde tüm .py dosyaları ve kullanılan kütüphaneler, PyInstaller benzeri bir yöntemle tek bir çalıştırılabilir paket haline getirilir. Bu paket, gömülü bir Python yorumlayıcısı ve gerekli tüm bağımlılıkları içerir
pyinstaller.org
, böylece hedefine Python kurulumu olmadan da çalışabilir. Üretilen çıktı Windows’ta .exe, Linux/macOS’ta tek bir çalıştırılabilir binary olabilir. Araç, PyInstaller’ın one-file modunu çağırarak veya benzeri bir freeze tekniği ile bunu gerçekleştirecektir. Böylece örneğin bir Flask web uygulaması veya bir komut satırı aracı, kullanıcı sisteminde Python olmadan sadece bu tek dosya ile çalışabilir.
Java: Java projeleri, tüm sınıf dosyalarını ve JAR bağımlılıklarını bir araya getiren fat JAR (ya da uber-JAR) formatında paketlenecektir. Fat JAR, uygulamanın kendi kodu ile birlikte tüm harici JAR’ları tek bir JAR içinde barındırır
imagej.net
. Bu sayede uygulama “all-in-one” bir yapıda olur ve ek bir sınıf yoluna (classpath) ihtiyaç duymadan çalışır. Örneğin Maven Shade eklentisi veya Gradle fatJar görevleri bu işi yapar. Bu araç da benzerini otomatik gerçekleştirip proje-tam.jar gibi bir çıktı üretecek. Tek dosya olduğu için kurulumu sunucuya sadece bu dosyayı kopyalamak kadar basittir ve birden çok JAR ile sürüm uyumsuzluğu yaşanmaz
imagej.net
. (Not: Çalıştırmak için hedef sistemde uygun JVM’nin bulunması gerekir, zira fat JAR içinde JVM değil, sadece kod ve kütüphaneler bulunur.) İleri bir özellik olarak, eğer kurulumu daha da kolaylaştırmak istenirse, opsiyonel olarak GraalVM ile native image derlemesi yaparak JVM ihtiyacını da ortadan kaldıran tek bir ikili üretimi de düşünülebilir.
C# / .NET: .NET Core/5+ projeleri, Microsoft’un sağladığı tek dosya publish seçeneği ile paketlenecektir. .NET için “publish single file” özelliği, uygulama ve tüm gerekli .NET runtime kitaplıklarını tek bir .exe (veya platforma göre uygun uzantılı) dosyada birleştirir
stackoverflow.com
. Çalışma anında .NET 5 itibariyle bu dosya içinden bağımlılıklar doğrudan bellekten yüklendiği için performans kaybı olmadan çalışır ve kullanıcıya dağıtım basitleşir
stackoverflow.com
. Aracımız, .NET projelerini tespit ederse arkada dotnet publish /p:PublishSingleFile=true komutunu uygun parametrelerle çalıştırarak bu tek dosya çıktıyı alacaktır.
Go: Go dili, doğası gereği zaten statik olarak derlenmiş tek bir ikili dosya üretir. Araç, bir Go projesi tespit ettiğinde go build komutunu çağırarak platforma özel tek bir binary elde edecek. Go’nun derleyicisi tüm bağımlılıkları statik olarak bağladığından çıkan binary doğrudan çalıştırılabilir (harici kütüphanelere ihtiyaç duymaz). Bu da özellikle konteynerleştime veya sunucu dağıtımı için idealdir.
Diğer Diller: C/C++ projeleri (özellikle CMake tabanlıysa) için statik link edilmiş bir binary üretimi, Rust projeleri için yine cargo build --release ile tek binary, Ruby veya PHP gibi diller için ise belki sıkıştırılmış paket (ör. Ruby için Traveling Ruby, PHP için Phar) yöntemleri değerlendirilebilir. İlk sürümde odak yukarıdaki ana dillerdedir fakat tasarım itibariyle yeni diller eklemek mümkündür. Her dil desteği için language_adapters klasöründe bir adaptör implementasyonu yer alacak ve gerektiğinde o dilin derleyici araçlarını kullanacaktır.
Kullanıcı Senaryoları
Senaryo 1 – Hızlı Dağıtım (JavaScript Web Uygulaması): Bir front-end web uygulaması geliştiren Ayşe, projesinde birçok JS/TS dosyası ve npm bağımlılığı kullanıyor. Uygulamasını sunucuya her dağıtmak istediğinde tüm dosyaları kopyarmak yerine CLI aracını kullanarak tek bir paket haline getiriyor. tekdosya build ./AyseProjesi -o cikti/app.bundle.js komutu ile tüm kaynaklar minify edilmiş tek bir dosya oluyor. Bu dosyayı sunucuya yükleyip <script> ile dahil ettiğinde uygulaması sorunsuz çalışıyor. Böylece hem dosya transferi azalıyor hem de sunucuda yükleme hızı artıyor (daha az HTTP isteği ile tüm uygulama yüklendiği için)
bun.com
. Ayşe, bu süreci CI pipeline’ına entegre ederek her commit sonrası otomatik tek dosya paketini oluşturuyor.
Senaryo 2 – Taşınabilir Araç (Python Script): Veri analisti Berk, Python ile bir komut satırı aracı yazdı ve bunu teknik olmayan ekip arkadaşlarının da kullanmasını istiyor. CLI aracını çalıştırarak Python projesini tek exe’ye dönüştürüyor: tekdosya build ./BerkAraci --target win32 -o BerkAraci.exe. Araç, Berk’in tüm .py kodunu, kullandığı kütüphaneleri ve Python yorumlayıcısını tek bir yürütülebilir dosyada topluyor
pyinstaller.org
. Berk bu .exeyi ekip arkadaşlarına veriyor; onlar herhangi bir Python kurulumu yapmadan aracı çift tıklayıp kullanabiliyor. Bu, Berk’e hem zaman kazandırdı hem de kurulum hatalarını engelledi.
Senaryo 3 – Kurumsal Mikroservis Dağıtımı (Java + Node Çoklu Proje): Bir şirket, arka planda Java ile yazılmış bir API servisi ve ön yüzde React (Node.js) ile yazılmış bir panelden oluşan bir uygulamaya sahip. Bu iki ayrı proje için CLI aracını kullanıyor
```

## main.py
```
import argparse
import sys
from pathlib import Path

from logging_utils import Logger, LogLevel
from error_types import OryonError
from models import BuildOptions, SummaryOptions
from core_analyzer import analyze_project
from bundler_engine import build_project
from prompt_writer import write_project_summary
from ignore_rules import load_ignore_rules
from git_utils import is_git_url, checkout_repo
from config_loader import load_config
from manifest_writer import write_manifest
from deps_writer import write_dependencies
from doctor import check_prereqs
from utils import remove_oryon_dirs


def _add_common_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("project", type=str, help="Path to project directory or Git URL")
    parser.add_argument("-o", "--output", type=str, default=None, help="Output file path")
    parser.add_argument("--target", type=str, default=None, help="Target runtime or OS (e.g., win-x64, linux-x64)")
    parser.add_argument("--platform", type=str, default=None, help="Target platform override")
    parser.add_argument("--arch", type=str, default=None, help="Target architecture override")
    parser.add_argument("--exclude-file", type=str, default=None, help="Path to extra exclude patterns file")
    parser.add_argument("--exclude", action="append", default=None, help="Additional glob exclude pattern (repeatable)")
    parser.add_argument("--include", action="append", default=None, help="Force-include glob pattern (repeatable)")
    parser.add_argument("--config", type=str, default=None, help="Optional config file (oryon.yml/yaml/json)")
    parser.add_argument("--profile", type=str, default=None, help="Optional config profile to merge")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
    parser.add_argument("--log-file", type=str, default=None, help="Write logs to file")
    parser.add_argument("--dry-run", action="store_true", help="Only analyze and plan, do not build")
    parser.add_argument("--timeout", type=int, default=1800, help="Per-tool timeout seconds (default 1800)")
    parser.add_argument("--entry", type=str, default=None, help="Optional explicit entrypoint (adapter-specific)")
    parser.add_argument("--accept-risk", action="store_true", help="Acknowledge that external build tools may execute project-defined scripts/plugins")
    parser.add_argument("--threads", type=int, default=0, help="Thread count for analysis (0=auto)")
    parser.add_argument("--containerize", action="store_true", help="Run build inside a container")
    parser.add_argument("--container-engine", type=str, default="docker", help="Container engine: docker or podman")
    parser.add_argument("--container-image", type=str, default=None, help="Container image to use for build")
    parser.add_argument("--container-network", type=str, default="none", help="Container network mode (none|bridge|host)")
    parser.add_argument("--manifest-out", type=str, default=None, help="Write build manifest JSON to this path")
    parser.add_argument("--multi", action="store_true", help="Build with all matching adapters (multi-language projects)")
    parser.add_argument("--output-dir", type=str, default=None, help="When --multi, write all artifacts to this directory")
    parser.add_argument("--no-sanitize-env", action="store_true", help="Do not sanitize environment variables passed to toolchains")
    parser.add_argument("--deps-out", type=str, default=None, help="Write extracted dependencies to JSON")
    parser.add_argument("--sbom-out", type=str, default=None, help="Write CycloneDX SBOM to JSON")
    parser.add_argument("--spdx-out", type=str, default=None, help="Write SPDX SBOM to JSON")
    parser.add_argument("--write-checksum-files", action="store_true", help="Write <artifact>.sha256 files next to outputs")
    parser.add_argument("--use-cache", action="store_true", help="Enable build cache (skip if inputs/options unchanged)")
    parser.add_argument("--keep-tmp", action="store_true", help="Keep temporary directories (e.g., cloned repos)")


def build_cmd(args: argparse.Namespace, logger: Logger) -> int:
    project_input = args.project
    output_path = Path(args.output) if args.output else None

    try:
        checkout = None
        proj_path = project_input
        if is_git_url(project_input):
            tmp_base = Path(".oryon") / "tmp"
            logger.info(f"Cloning repository: {project_input}")
            checkout = checkout_repo(project_input, base_tmp=tmp_base, logger=logger)
            proj_path = str(checkout.path)

        # Load config from file if exists
        cfg = load_config(Path(proj_path), args.config, logger=logger, profile=args.profile)

        ignore = load_ignore_rules(
            proj_path,
            extra_file=args.exclude_file,
            extra_patterns=args.exclude or [],
            include_patterns=(args.include or []) + (cfg.get("include") or [] if isinstance(cfg.get("include"), list) else []),
            logger=logger,
        )
        # merge config excludes
        cfg_ex = cfg.get("exclude") if isinstance(cfg.get("exclude"), list) else []
        ignore.patterns.extend([x for x in cfg_ex if isinstance(x, str)])

        analysis = analyze_project(
            proj_path,
            ignore=ignore,
            logger=logger,
            threads=int(cfg.get("threads", args.threads or 0)),
        )

        opt_target = (args.target or cfg.get("target"))
        opt_platform = (args.platform or cfg.get("platform"))
        opt_arch = (args.arch or cfg.get("arch"))
        opt_timeout = int(cfg.get("timeout", args.timeout))
        opt_entry = Path(args.entry).resolve() if args.entry else (Path(cfg.get("entry")).resolve() if cfg.get("entry") else None)
        options = BuildOptions(
            output_path=output_path,
            target=opt_target,
            platform=opt_platform,
            arch=opt_arch,
            timeout_seconds=opt_timeout,
            dry_run=args.dry_run,
            entrypoint=opt_entry,
            accept_risk=args.accept_risk,
            threads=int(cfg.get("threads", args.threads or 0)),
            containerize=bool(cfg.get("containerize", args.containerize)),
            container_engine=str(cfg.get("container_engine", args.container_engine or "docker")),
            container_image=str(cfg.get("container_image", args.container_image or "")) or None,
            container_network=str(cfg.get("container_network", args.container_network or "none")),
            manifest_out=Path(args.manifest_out) if args.manifest_out else (Path(cfg.get("manifest_out")) if cfg.get("manifest_out") else None),
            extra=cfg,
            multi=bool(args.multi),
            output_dir=Path(args.output_dir) if args.output_dir else None,
            sanitize_env=not args.no_sanitize_env,
            use_cache=bool(args.use_cache or cfg.get("use_cache", False)),
        )

        if args.dry_run:
            logger.info("Dry-run complete. Analysis summary:")
            logger.info(analysis.pretty())
            return 0

        if not args.accept_risk:
            logger.warn("Building may invoke external toolchains that execute project-defined scripts or plugins. Use --accept-risk to suppress this warning.")
        if options.multi:
            from bundler_engine import build_project_multi
            results = build_project_multi(analysis, options, logger=logger)
            for r in results:
                logger.info(f"Build succeeded: {r.output_file} ({r.adapter_name})")
            if options.manifest_out:
                write_manifest(analysis, results, options, logger=logger)
            if args.deps_out:
                write_dependencies(analysis.root_dir, output=Path(args.deps_out), logger=logger)
            if args.sbom_out:
                from sbom_writer import write_cyclonedx
                write_cyclonedx(analysis.root_dir, Path(args.sbom_out), logger=logger)
            if args.spdx_out:
                from sbom_spdx_writer import write_spdx
                write_spdx(analysis.root_dir, Path(args.spdx_out), logger=logger)
            if args.write_checksum_files:
                from cache_utils import sha256_file
                for r in results:
                    p = Path(r.output_file)
                    try:
                        h = sha256_file(p)
                        (p.parent / (p.name + ".sha256")).write_text(f"{h}  {p.name}\n", encoding="utf-8")
                    except Exception:
                        pass
        else:
            build_result = build_project(analysis, options, logger=logger)
            logger.info(f"Build succeeded: {build_result.output_file}")
            if options.manifest_out:
                write_manifest(analysis, build_result, options, logger=logger)
            if args.deps_out:
                write_dependencies(analysis.root_dir, output=Path(args.deps_out), logger=logger)
            if args.sbom_out:
                from sbom_writer import write_cyclonedx
                write_cyclonedx(analysis.root_dir, Path(args.sbom_out), logger=logger)
            if args.spdx_out:
                from sbom_spdx_writer import write_spdx
                write_spdx(analysis.root_dir, Path(args.spdx_out), logger=logger)
            if args.write_checksum_files:
                from cache_utils import sha256_file
                p = Path(build_result.output_file)
                try:
                    h = sha256_file(p)
                    (p.parent / (p.name + ".sha256")).write_text(f"{h}  {p.name}\n", encoding="utf-8")
                except Exception:
                    pass
        return 0
    except OryonError as e:
        logger.error(f"Error: {e}")
        return 2
    finally:
        try:
            if 'checkout' in locals() and checkout and checkout.should_cleanup and not args.keep_tmp:
                import shutil
                shutil.rmtree(checkout.path, ignore_errors=True)
        except Exception:
            logger.warn("Warning: failed to cleanup temporary checkout directory")


def summary_cmd(args: argparse.Namespace, logger: Logger) -> int:
    project_input = args.project
    output_path = Path(args.output) if args.output else None

    try:
        checkout = None
        proj_path = project_input
        if is_git_url(project_input):
            tmp_base = Path(".oryon") / "tmp"
            logger.info(f"Cloning repository: {project_input}")
            checkout = checkout_repo(project_input, base_tmp=tmp_base, logger=logger)
            proj_path = str(checkout.path)

        cfg = load_config(Path(proj_path), args.config, logger=logger)
        ignore = load_ignore_rules(
            proj_path,
            extra_file=args.exclude_file,
            extra_patterns=args.exclude or [],
            logger=logger,
        )
        analysis = analyze_project(proj_path, ignore=ignore, logger=logger, threads=int(cfg.get("threads", args.threads or 0)))
        options = SummaryOptions(
            output_path=output_path,
            max_files=int(cfg.get("summary_max_files", 200)),
            max_bytes_per_file=int(cfg.get("summary_max_bytes", 16 * 1024)),
        )
        write_project_summary(analysis, options, logger=logger)
        if output_path:
            logger.info(f"Summary written to {output_path}")
        return 0
    except OryonError as e:
        logger.error(f"Error: {e}")
        return 2
    finally:
        try:
            if 'checkout' in locals() and checkout and checkout.should_cleanup and not args.keep_tmp:
                import shutil
                shutil.rmtree(checkout.path, ignore_errors=True)
        except Exception:
            logger.warn("Warning: failed to cleanup temporary checkout directory")


def main(argv: list[str] | None = None) -> int:
    argv = argv or sys.argv[1:]

    parser = argparse.ArgumentParser(
        prog="oryon",
        description="Oryon – Universal Single-File Builder CLI",
    )

    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser = subparsers.add_parser("build", help="Analyze and build project as a single distributable file")
    _add_common_args(build_parser)

    summary_parser = subparsers.add_parser("summary", help="Generate a sanitized project summary/prompt")
    _add_common_args(summary_parser)

    clean_parser = subparsers.add_parser("clean", help="Remove Oryon temp/cache/artifacts in the project")
    clean_parser.add_argument("project", type=str, nargs="?", default=".", help="Path to project directory")
    clean_parser.add_argument("--deep", action="store_true", help="Remove all .oryon/* including artifacts and tmp")

    doctor_parser = subparsers.add_parser("doctor", help="Check toolchain prerequisites for this project")
    doctor_parser.add_argument("project", type=str, nargs="?", default=".", help="Path to project directory or Git URL")
    doctor_parser.add_argument("--verbose", action="store_true", help="Verbose output")

    version_parser = subparsers.add_parser("version", help="Show Oryon version")

    args = parser.parse_args(argv)
    # Top-level --log-file support
    log_file = None
    if hasattr(args, 'log_file'):
        log_file = args.log_file
    logger = Logger(level=LogLevel.DEBUG if args.verbose else LogLevel.INFO, log_file=log_file)

    if args.command == "build":
        return build_cmd(args, logger)
    elif args.command == "summary":
        return summary_cmd(args, logger)
    elif args.command == "clean":
        return clean_cmd(args, logger)
    elif args.command == "doctor":
        return doctor_cmd(args, logger)
    elif args.command == "version":
        print("oryon 0.1.0")
        return 0
    else:
        logger.error("Unknown command")
        return 2
def clean_cmd(args: argparse.Namespace, logger: Logger) -> int:
    root = Path(args.project).resolve()
    try:
        remove_oryon_dirs(root, deep=args.deep, logger=logger)
        logger.info(f"Cleaned .oryon files under {root}")
        return 0
    except Exception as e:
        logger.error(f"Clean failed: {e}")
        return 2


def doctor_cmd(args: argparse.Namespace, logger: Logger) -> int:
    project_input = args.project
    try:
        checkout = None
        proj_path = project_input
        if is_git_url(project_input):
            tmp_base = Path(".oryon") / "tmp"
            logger.info(f"Cloning repository: {project_input}")
            checkout = checkout_repo(project_input, base_tmp=tmp_base, logger=logger)
            proj_path = str(checkout.path)
        ignore = load_ignore_rules(proj_path, extra_file=None, extra_patterns=[], logger=logger)
        analysis = analyze_project(proj_path, ignore=ignore, logger=logger)
        report = check_prereqs(analysis, logger=logger)
        print(report)
        return 0
    except OryonError as e:
        logger.error(f"Error: {e}")
        return 2
    finally:
        try:
            if 'checkout' in locals() and checkout and checkout.should_cleanup:
                import shutil
                shutil.rmtree(checkout.path, ignore_errors=True)
        except Exception:
            logger.warn("Warning: failed to cleanup temporary checkout directory")
```

## bundler_engine.py
```
from __future__ import annotations

from pathlib import Path
from typing import List

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language
from error_types import BuildFailedError
from cache_utils import (
    compute_build_fingerprint,
    load_cache,
    save_cache,
    get_cached_entry,
    set_cached_entry,
    sha256_file,
)
from exec_runner import ContainerOptions
from tooling_info import collect_tool_versions
from language_adapters import (
    PythonAdapter,
    JSTypescriptAdapter,
    JavaAdapter,
    DotNetAdapter,
    GoAdapter,
)


def build_project(analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
    adapters = [
        PythonAdapter(),
        JSTypescriptAdapter(),
        JavaAdapter(),
        DotNetAdapter(),
        GoAdapter(),
        RustAdapter(),
        CCppAdapter(),
    ]

    # Select adapter by language priority order
    for adapter in adapters:
        if adapter.can_handle(analysis):
            logger.info(f"Using adapter: {adapter.name}")
            # Cache check
            if options.use_cache and options.output_path:
                # include tool versions in fingerprint to avoid stale cache across upgrades
                co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
                ver_cmds = _version_cmds_for_adapter(adapter.name)
                versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
                salt = "|".join(sorted(versions.values())) if versions else ""
                base_fp = compute_build_fingerprint(analysis, options, adapter.name)
                import hashlib
                fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
                cache = load_cache(analysis.root_dir)
                ent = get_cached_entry(cache, adapter.name, options.output_path)
                if ent and ent.get("fingerprint") == fp and options.output_path.exists():
                    try:
                        cur_sha = sha256_file(options.output_path)
                        if cur_sha == ent.get("artifact_sha256"):
                            logger.info("Cache hit: skipping build")
                            return BuildResult(output_file=options.output_path, adapter_name=adapter.name)
                    except Exception:
                        pass
            res = adapter.build(analysis, options, logger=logger)
            # Save cache
            if options.use_cache and options.output_path and res.output_file.exists():
                try:
                    co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
                    ver_cmds = _version_cmds_for_adapter(adapter.name)
                    versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
                    salt = "|".join(sorted(versions.values())) if versions else ""
                    base_fp = compute_build_fingerprint(analysis, options, adapter.name)
                    import hashlib
                    fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
                    sha = sha256_file(res.output_file)
                    cache = load_cache(analysis.root_dir)
                    set_cached_entry(cache, adapter.name, options.output_path, fp, sha)
                    save_cache(analysis.root_dir, cache)
                except Exception:
                    pass
            return res

    # If none matched
    langs = ", ".join(l.value for l in analysis.languages)
    raise BuildFailedError(f"No suitable adapter found for languages: [{langs or 'unknown'}]")


def build_project_multi(analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> list[BuildResult]:
    adapters = [
        PythonAdapter(),
        JSTypescriptAdapter(),
        JavaAdapter(),
        DotNetAdapter(),
        GoAdapter(),
        RustAdapter(),
        CCppAdapter(),
    ]
    results: list[BuildResult] = []
    matched = [a for a in adapters if a.can_handle(analysis)]
    if not matched:
        langs = ", ".join(l.value for l in analysis.languages)
        raise BuildFailedError(f"No suitable adapters for languages: [{langs or 'unknown'}]")
    outdir = options.output_dir or (analysis.root_dir / ".oryon" / "artifacts")
    outdir.mkdir(parents=True, exist_ok=True)
    for adapter in matched:
        logger.info(f"Building with adapter: {adapter.name}")
        # Derive per-adapter output filename if not provided
        template = (options.extra.get("artifact_template") if isinstance(options.extra, dict) else None) or "{project}.{adapter}"
        name = template.format(project=analysis.root_dir.name, adapter=adapter.name.replace(':','_'))
        # Choose extension heuristics
        ext = ""
        if "python" in adapter.name:
            ext = ".exe" if (options.target or "").startswith("win") else ""
        elif "js" in adapter.name:
            ext = ".bundle.js"
        elif "java" in adapter.name:
            ext = ".jar"
        elif "net" in adapter.name:
            ext = ".exe" if (options.target or "").startswith("win") else ""
        # else keep no extension
        per_out = outdir / (name + ext)
        local_opts = BuildOptions(**{**options.__dict__})
        local_opts.output_path = per_out
        # Cache check for each adapter
        if options.use_cache:
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            ver_cmds = _version_cmds_for_adapter(adapter.name)
            versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
            salt = "|".join(sorted(versions.values())) if versions else ""
            base_fp = compute_build_fingerprint(analysis, local_opts, adapter.name)
            import hashlib
            fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
            cache = load_cache(analysis.root_dir)
            ent = get_cached_entry(cache, adapter.name, per_out)
            if ent and ent.get("fingerprint") == fp and per_out.exists():
                try:
                    if sha256_file(per_out) == ent.get("artifact_sha256"):
                        logger.info("Cache hit: skipping build")
                        results.append(BuildResult(output_file=per_out, adapter_name=adapter.name))
                        continue
                except Exception:
                    pass
        res = adapter.build(analysis, local_opts, logger=logger)
        if options.use_cache and res.output_file.exists():
            try:
                co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
                ver_cmds = _version_cmds_for_adapter(adapter.name)
                versions = collect_tool_versions(ver_cmds, cwd=analysis.root_dir, timeout=10, container=co, logger=logger)
                salt = "|".join(sorted(versions.values())) if versions else ""
                base_fp = compute_build_fingerprint(analysis, local_opts, adapter.name)
                import hashlib
                fp = hashlib.sha256((base_fp + salt).encode()).hexdigest()
                sha = sha256_file(res.output_file)
                cache = load_cache(analysis.root_dir)
                set_cached_entry(cache, adapter.name, per_out, fp, sha)
                save_cache(analysis.root_dir, cache)
            except Exception:
                pass
        results.append(res)
    return results


def _version_cmds_for_adapter(adapter_name: string) -> list[list[str]]:  # type: ignore[name-defined]
    name = adapter_name
    if name.startswith("python"):
        return [["pyinstaller", "--version"], ["python3", "--version"]]
    if name.startswith("js-ts") or "js" in name:
        # we try esbuild and node
        return [["esbuild", "--version"], ["node", "--version"], ["bun", "--version"], ["npx", "--version"]]
    if name.startswith("java"):
        return [["java", "-version"], ["mvn", "-v"], ["gradle", "-v"]]
    if "net" in name:
        return [["dotnet", "--version"]]
    if "go" in name:
        return [["go", "version"]]
    if "rust" in name:
        return [["rustc", "--version"], ["cargo", "--version"]]
    if "c-cpp" in name or "c-cpp-build" in name:
        return [["cmake", "--version"], ["make", "--version"], ["gcc", "--version"], ["g++", "--version"], ["clang++", "--version"]]
    return []
```

## language_adapters/cc_adapter.py
```
from __future__ import annotations

import os
import stat
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult


class CCppAdapter:
    name = "c-cpp-build"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        # Detect C/C++ via common indicators
        if any(f.path.name == "CMakeLists.txt" for f in analysis.files):
            return True
        if any(f.path.name == "Makefile" for f in analysis.files):
            return True
        return any(str(f.path).endswith(ext) for f in analysis.files for ext in (".c", ".cc", ".cpp", ".cxx"))

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        root = analysis.root_dir
        out = options.output_path or (root / root.name)
        out.parent.mkdir(parents=True, exist_ok=True)

        # CMake path
        if any((root / "CMakeLists.txt").exists() for _ in [0]):
            if which("cmake") is None:
                raise BuildFailedError("cmake not found in PATH")
            bdir = root / ".oryon" / "cmake_build"
            bdir.mkdir(parents=True, exist_ok=True)
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(["cmake", "-S", str(root), "-B", str(bdir), "-DCMAKE_BUILD_TYPE=Release"], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            run_tool(["cmake", "--build", str(bdir), "--config", "Release", "--parallel"], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            produced = self._find_likely_executable(bdir)
            if produced is None:
                raise BuildFailedError("CMake did not produce an executable (looked for executable files in build dir)")
            if out.exists():
                try:
                    out.unlink()
                except OSError:
                    pass
            produced.replace(out)
            versions = collect_tool_versions([["cmake", "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":cmake", tool_versions=versions)

        # Makefile path
        if (root / "Makefile").exists():
            if which("make") is None:
                raise BuildFailedError("make not found in PATH")
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(["make", "-j"], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            produced = self._find_likely_executable(root)
            if produced is None:
                # also look under common dirs
                for sub in (root / "bin", root / "build", root / "out"):
                    if sub.exists():
                        produced = self._find_likely_executable(sub)
                        if produced:
                            break
            if produced is None:
                raise BuildFailedError("make completed but no executable found")
            if out.exists():
                try:
                    out.unlink()
                except OSError:
                    pass
            produced.replace(out)
            versions = collect_tool_versions([["make", "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":make", tool_versions=versions)

        # Single-source compile
        c_files = list(root.glob("*.c"))
        cpp_files = list(root.glob("*.cc")) + list(root.glob("*.cpp")) + list(root.glob("*.cxx"))
        if len(c_files) == 1 and not cpp_files:
            if which("gcc") is None:
                raise BuildFailedError("gcc not found in PATH")
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(["gcc", "-O2", str(c_files[0]), "-o", str(out)], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([["gcc", "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":gcc", tool_versions=versions)
        if len(cpp_files) == 1 and not c_files:
            compiler = "g++" if which("g++") else ("clang++" if which("clang++") else None)
            if not compiler:
                raise BuildFailedError("No C++ compiler found (g++/clang++)")
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool([compiler, "-O2", str(cpp_files[0]), "-o", str(out)], cwd=root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([[compiler, "--version"]], cwd=root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + f":{compiler}", tool_versions=versions)

        raise BuildFailedError("Could not determine build strategy for C/C++ project (need CMake, Makefile, or single source file)")

    def _find_likely_executable(self, base: Path) -> Path | None:
        candidates = []
        for p in base.rglob("*"):
            if not p.is_file():
                continue
            mode = p.stat().st_mode
            if os.name == "nt":
                if p.suffix.lower() == ".exe":
                    candidates.append(p)
            else:
                if mode & stat.S_IXUSR:
                    candidates.append(p)
        if not candidates:
            return None
        return max(candidates, key=lambda q: q.stat().st_size)
```

## language_adapters/java_adapter.py
```
from __future__ import annotations

import os
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
import zipfile
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class JavaAdapter:
    name = "java-fatjar"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.JAVA in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name + ".jar"))
        out.parent.mkdir(parents=True, exist_ok=True)

        # Prefer Maven Shade: mvn -q -DskipTests package
        pom = project_root / "pom.xml"
        gradle = project_root / "build.gradle"
        gradlekts = project_root / "build.gradle.kts"

        if pom.exists() and which("mvn"):
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            mvn_args = ["mvn", "-q"]
            if options.extra.get("java_maven_skip_tests", True):
                mvn_args.append("-DskipTests")
            mvn_args.append("package")
            run_tool(mvn_args, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            # Find the shaded jar under target
            target_dir = project_root / "target"
            jars = sorted(target_dir.glob("*.jar"), key=lambda p: p.stat().st_mtime, reverse=True)
            if not jars:
                raise BuildFailedError("No JAR produced by Maven build; ensure Shade plugin is configured")
            chosen = jars[0]
            if out.exists():
                out.unlink(missing_ok=True)  # type: ignore[attr-defined]
            chosen.replace(out)
            versions = collect_tool_versions([["java", "-version"], ["mvn", "-v"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":maven", tool_versions=versions)

        if (gradle.exists() or gradlekts.exists()) and which("gradle"):
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            task = str(options.extra.get("java_gradle_task", "shadowJar"))
            run_tool(["gradle", task], cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            build_libs = project_root / "build" / "libs"
            jars = sorted(build_libs.glob("*all.jar")) or sorted(build_libs.glob("*.jar"))
            if not jars:
                raise BuildFailedError("No JAR produced by Gradle build; ensure shadowJar is configured")
            chosen = jars[0]
            if out.exists():
                out.unlink(missing_ok=True)  # type: ignore[attr-defined]
            chosen.replace(out)
            versions = collect_tool_versions([["java", "-version"], ["gradle", "-v"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            # Optional ProGuard shrink if configured
            pro_cfg = options.extra.get("java_proguard_config")
            if pro_cfg and which("proguard"):
                run_tool(["proguard", f"@{pro_cfg}"], cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
                out_override = options.extra.get("java_proguard_out")
                if out_override:
                    p = Path(out_override)
                    if p.exists():
                        out = p
            elif options.extra.get("java_proguard_auto") and which("proguard") and options.extra.get("java_proguard_libraryjars"):
                # Try to infer Main-Class from manifest and generate a minimal proguard config
                main_class = None
                try:
                    with zipfile.ZipFile(out, 'r') as zf:
                        with zf.open('META-INF/MANIFEST.MF') as mf:
                            text = mf.read().decode('utf-8', errors='ignore')
                            for line in text.splitlines():
                                if line.strip().startswith('Main-Class:'):
                                    main_class = line.split(':', 1)[1].strip()
                                    break
                except Exception:
                    pass
                if main_class:
                    cfg_path = project_root / '.oryon' / 'proguard-auto.pro'
                    cfg_path.parent.mkdir(parents=True, exist_ok=True)
                    out_shrunk = out.with_suffix('.min.jar')
                    libs = options.extra.get('java_proguard_libraryjars')
                    cfg = f"""
-injars {out}
-outjars {out_shrunk}
-libraryjars {libs}
-dontoptimize
-dontobfuscate
-dontnote
-dontwarn
-keep class {main_class} {{ public static void main(java.lang.String[]); }}
""".strip()
                    cfg_path.write_text(cfg, encoding='utf-8')
                    run_tool(["proguard", f"@{cfg_path}"], cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
                    if out_shrunk.exists():
                        out = out_shrunk
            return BuildResult(output_file=out, adapter_name=self.name + ":gradle", tool_versions=versions)

        raise BuildFailedError("Neither Maven nor Gradle build detected/available for Java project")
```

## README.md
```
Oryon – Universal Single‑File Builder CLI
========================================

Purpose
- Analyze multi‑file projects and package them into a single distributable file with language‑specific toolchains.
- Generate a safe, sanitized project summary (prompt) for documentation or LLM input.

Key Features
- Automatic project analysis: language(s), dependency hints, entrypoints
- Language adapters: Python (PyInstaller), JS/TS (esbuild/bun/npx), Java (Maven/Gradle), .NET (single‑file publish), Go (go build), Rust (cargo), C/C++ (CMake/Makefile/single‑file)
- Secure summary generation: ignores secrets and binaries, redacts common secrets
- Cross‑platform CLI with verbose logs and dry‑run mode

Quick Start
- Run without installation: `python3 main.py --help`
- Generate summary: `python3 main.py summary /path/to/project_or_git_url -o summary.md --verbose`
- Build single file: `python3 main.py build /path/to/project_or_git_url -o out/file --accept-risk`

CLI
- Global options (per command):
  - `-o, --output <path>`: Output file path (summary/build)
  - `--target <rid>`: Target runtime (e.g., `win-x64`) for .NET; or general hint
  - `--platform <name>` and `--arch <name>`: Additional build hints (adapter‑specific)
  - `--exclude-file <path>`: Extra ignore patterns file (gitignore syntax‑like)
  - `--exclude <glob>`: Extra exclude glob (repeatable)
  - `--include <glob>`: Force-include glob (repeatable)
  - `--config <path>`: Config file `oryon.yml|yaml|json`
  - `--threads <n>`: Thread count for analysis (0=auto)
  - `--entry <file>`: Explicit entrypoint (adapter‑specific)
  - `--verbose`: Verbose logs
  - `--dry-run`: Analyze and plan, do not build (build only)
  - `--timeout <seconds>`: Per‑tool timeout (default 1800)
  - `--log-file <path>`: Write logs to a file
  - `--accept-risk`: Acknowledge external toolchains may run project scripts/plugins
- Container mode: `--containerize --container-engine docker|podman --container-image <image> [--container-network none|bridge|host]`
- Build manifest: `--manifest-out path/to/manifest.json`
  - Dependency report: `--deps-out path/to/deps.json`
  - Multi-adapter build: `--multi [--output-dir .oryon/artifacts]`
  - Env sanitization: `--no-sanitize-env` to disable (default: sanitized)
  - SBOM (CycloneDX): `--sbom-out path/to/sbom.json`
  - SPDX SBOM: `--spdx-out path/to/spdx.json`
  - Build cache: `--use-cache` to skip if inputs/options unchanged
  - Checksums: `--write-checksum-files` to write `<artifact>.sha256`

Language Adapters & Prerequisites
- Python: requires `pyinstaller` in PATH. Entry heuristics: `__main__.py`, single `.py`, or `main.py`.
- JS/TS: prefers `esbuild`, falls back to `bun build` or `npx esbuild`. Entry: `package.json` main/module/exports, or `src/index.(ts|js)`, else first `.ts`/`.js`.
- Java: `mvn` (Shade) or `gradle` (`shadowJar`) must be available. Output copied to `-o` path.
- .NET: requires `dotnet`. Publishes single file in Release, copies largest produced file.
- Go: requires `go`. Runs `go build -o <output>`.
- Rust: requires `cargo`. Runs `cargo build --release` (and `--target` if given), copies the produced binary.
- C/C++: prefers `cmake` (out of source build), else `make`, else single‑file compile via `gcc/g++/clang++`.

Security & Privacy
- Excludes common secret files by default: `.env`, `*.pem`, `*.key`, `*secret*`, `id_rsa`, etc.
- Honors `.gitignore`, `.oryonignore`, `.bundleignore`, and optional `.secignore` for summary/build input scope.
- Redacts high‑risk patterns in summaries (private keys, API keys, passwords).
- Skips binaries and large assets; reads limited snippets for summaries.

Project Layout
- `main.py`: CLI entry and command dispatch
- `core_analyzer.py`: project scan and language detection
- `bundler_engine.py`: adapter orchestration
- `language_adapters/`: per‑language builders
- `prompt_writer.py`: summary/prompt generator
- `ignore_rules.py` + `fs_utils.py`: secure walking and ignore handling
- `command_runner.py`: safe subprocess execution with timeouts

Notes
- Building requires the respective toolchains in PATH (or use container mode below); errors are explicit and actionable.
- Git URLs supported (shallow clone to `.oryon/tmp`).
- No external Python dependencies are required for the CLI itself.

Artifacts & Manifest
- Manifest JSON includes artifact list (path, size, sha256), adapter names, tool versions, and system metadata.
- Dependencies JSON is a best‑effort extraction from common files (requirements.txt, package.json, pom.xml, .csproj, go.mod, Cargo.lock, etc.).
 - SBOM (CycloneDX) JSON lists third‑party components across ecosystems (best‑effort).
 - Optional ProGuard shrink: set in config `java_proguard_config` or enable `java_proguard_auto` with `java_proguard_libraryjars`.

Containerized Builds
- Add `--containerize --container-engine docker --container-image <image>` to run adapters inside a container.
- `--container-network none|bridge|host` controls network (default: none).
- Example: `python3 main.py build https://github.com/user/proj.git -o out/app --containerize --container-image myorg/oryon-build:latest --accept-risk`

Config File
- Optional `oryon.yml`/`oryon.yaml`/`oryon.json` in project root or `--config <path>`.
- Supported keys: 
  - General: `target`, `platform`, `arch`, `timeout`, `threads`, `entry`, `use_cache`
  - Container: `containerize`, `container_engine`, `container_image`, `container_network`
  - Outputs: `manifest_out`, `artifact_template`
  - Ignore: `exclude` (list), `include` (list)
  - Summary: `summary_max_files`, `summary_max_bytes`
  - Java shrink: `java_proguard_config`, `java_proguard_auto`, `java_proguard_libraryjars`, `java_gradle_task`, `java_maven_skip_tests`
  - .NET publish: `dotnet_trim`, `dotnet_self_contained`
  - Profiles: `profiles: { <name>: { ...overrides... } }` (use via `--profile <name>`)
- CLI flags override config values.
```

## language_adapters/js_ts_adapter.py
```
from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError, ToolNotFoundError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class JSTypescriptAdapter:
    name = "js-ts-bundler"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.JAVASCRIPT_TYPESCRIPT in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name + ".bundle.js"))
        out.parent.mkdir(parents=True, exist_ok=True)

        # Prefer esbuild if available; else try bun; else try npx esbuild; else fail
        entry = str(options.entrypoint) if options.entrypoint else self._detect_entry(project_root)
        esbuild = which("esbuild")
        if esbuild:
            platform = options.platform or "browser"
            cmd = ["esbuild", entry, "--bundle", f"--platform={platform}", f"--outfile={str(out)}", "--minify"]
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([["esbuild", "--version"], ["node", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":esbuild", tool_versions=versions)

        bun = which("bun")
        if bun:
            cmd = ["bun", "build", entry, "--minify", f"--out={str(out)}"]
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            # bun writes into folder; ensure expected path exists
            versions = collect_tool_versions([["bun", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":bun", tool_versions=versions)

        npx = which("npx")
        if npx:
            platform = options.platform or "browser"
            cmd = ["npx", "-y", "esbuild", entry, "--bundle", f"--platform={platform}", f"--outfile={str(out)}", "--minify"]
            co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
            run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)
            versions = collect_tool_versions([["npx", "--version"], ["node", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
            return BuildResult(output_file=out, adapter_name=self.name + ":npx-esbuild", tool_versions=versions)

        raise ToolNotFoundError("No JS bundler found (esbuild/bun/npx). Please install esbuild or bun.")

    def _detect_entry(self, project_root: Path) -> str:
        # Heuristics: check package.json main/module, else index.ts/js
        pkg = project_root / "package.json"
        if pkg.exists():
            try:
                import json
                data = json.loads(pkg.read_text(encoding="utf-8", errors="ignore"))
                for key in ("module", "main", "exports"):
                    v = data.get(key)
                    if isinstance(v, str):
                        p = (project_root / v).resolve()
                        if p.exists():
                            return str(p)
            except Exception:
                pass
        for name in ("src/index.tsx", "src/index.ts", "src/index.js", "index.ts", "index.js"):
            p = project_root / name
            if p.exists():
                return str(p)
        # Fallback: first .ts/.js file
        for f in project_root.glob("**/*.ts"):
            return str(f)
        for f in project_root.glob("**/*.js"):
            return str(f)
        # Ultimately fail
        raise BuildFailedError("Cannot determine JS/TS entry file (looked for package.json main/module or index.ts/js)")
```

## deps_writer.py
```
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, Any

from logging_utils import Logger


def _read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def _deps_python(root: Path) -> dict:
    data: dict = {}
    req = root / "requirements.txt"
    if req.exists():
        pkgs = []
        for line in _read_text(req).splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            pkgs.append(line)
        data["requirements.txt"] = pkgs
    pyproj = root / "pyproject.toml"
    if pyproj.exists():
        data["pyproject.toml"] = True
    return data


def _deps_js(root: Path) -> dict:
    data: dict = {}
    pkg = root / "package.json"
    if pkg.exists():
        try:
            j = json.loads(_read_text(pkg) or "{}")
        except Exception:
            j = {}
        deps = j.get("dependencies", {})
        dev = j.get("devDependencies", {})
        data["package.json"] = {
            "dependencies": deps,
            "devDependencies": dev,
        }
    lock = root / "package-lock.json"
    if lock.exists():
        data["package-lock.json"] = True
    yarn = root / "yarn.lock"
    if yarn.exists():
        data["yarn.lock"] = True
    pnpm = root / "pnpm-lock.yaml"
    if pnpm.exists():
        data["pnpm-lock.yaml"] = True
    return data


def _deps_java(root: Path) -> dict:
    data: dict = {}
    pom = root / "pom.xml"
    if pom.exists():
        # Best-effort: list <groupId>:<artifactId>:<version> entries
        deps = []
        text = _read_text(pom)
        for m in re.finditer(r"<dependency>\s*<groupId>(.*?)</groupId>\s*<artifactId>(.*?)</artifactId>\s*(?:<version>(.*?)</version>)?\s*</dependency>", text, re.DOTALL):
            grp, art, ver = m.group(1), m.group(2), m.group(3) or ""
            deps.append({"groupId": grp, "artifactId": art, "version": ver})
        data["pom.xml"] = deps
    gradle = root / "build.gradle"
    if gradle.exists():
        data["build.gradle"] = True
    gradlekts = root / "build.gradle.kts"
    if gradlekts.exists():
        data["build.gradle.kts"] = True
    return data


def _deps_dotnet(root: Path) -> dict:
    data: dict = {}
    for csproj in root.glob("**/*.csproj"):
        text = _read_text(csproj)
        pkgs = re.findall(r"<PackageReference Include=\"(.*?)\" Version=\"(.*?)\"", text)
        if pkgs:
            data[str(csproj.relative_to(root))] = [{"package": p, "version": v} for p, v in pkgs]
    return data


def _deps_go(root: Path) -> dict:
    data: dict = {}
    gomod = root / "go.mod"
    if gomod.exists():
        mods = []
        for line in _read_text(gomod).splitlines():
            line = line.strip()
            if line.startswith("require "):
                # require (module version)
                parts = line.split()
                if len(parts) >= 3:
                    mods.append({"module": parts[1], "version": parts[2]})
        data["go.mod"] = mods or True
    return data


def _deps_rust(root: Path) -> dict:
    data: dict = {}
    cargo = root / "Cargo.toml"
    lock = root / "Cargo.lock"
    if cargo.exists():
        data["Cargo.toml"] = True
    if lock.exists():
        # List package names/versions from lock
        deps = []
        for line in _read_text(lock).splitlines():
            if line.startswith("name = "):
                name = line.split("=", 1)[1].strip().strip('"')
            elif line.startswith("version = "):
                version = line.split("=", 1)[1].strip().strip('"')
                if 'name' in locals():
                    deps.append({"name": name, "version": version})
                    del name
        data["Cargo.lock"] = deps or True
    return data


def _deps_cc(root: Path) -> dict:
    data: dict = {}
    if (root / "CMakeLists.txt").exists():
        data["CMakeLists.txt"] = True
    if (root / "Makefile").exists():
        data["Makefile"] = True
    return data


def write_dependencies(root: Path, *, output: Path, logger: Logger) -> None:
    root = root.resolve()
    info: Dict[str, Any] = {
        "root": str(root),
        "python": _deps_python(root),
        "javascript": _deps_js(root),
        "java": _deps_java(root),
        ".net": _deps_dotnet(root),
        "go": _deps_go(root),
        "rust": _deps_rust(root),
        "c_cpp": _deps_cc(root),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(info, indent=2), encoding="utf-8")
    logger.info(f"Dependencies written to {output}")
```

## language_adapters/rust_adapter.py
```
from __future__ import annotations

import os
import re
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class RustAdapter:
    name = "rust-cargo"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        # Detect by Cargo.toml or .rs files
        if any(f.path.name == "Cargo.toml" for f in analysis.files):
            return True
        return any(str(f.path).endswith(".rs") for f in analysis.files)

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        if which("cargo") is None:
            raise BuildFailedError("cargo not found in PATH; install Rust toolchain")

        args = ["cargo", "build", "--release"]
        env = os.environ.copy()
        if options.target:
            args.extend(["--target", options.target])

        co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
        run_tool(args, cwd=project_root, timeout=options.timeout_seconds, env=env, logger=logger, container=co, sanitize_env=options.sanitize_env)

        # Determine release dir
        if options.target:
            release_dir = project_root / "target" / options.target / "release"
        else:
            release_dir = project_root / "target" / "release"
        if not release_dir.exists():
            raise BuildFailedError("Cargo build completed but release directory not found")

        # Try to read package name from Cargo.toml
        pkg_name = self._read_package_name(project_root / "Cargo.toml")
        if pkg_name:
            candidate = release_dir / (pkg_name + (".exe" if os.name == "nt" else ""))
            if candidate.exists():
                out = options.output_path or (project_root / pkg_name)
                out.parent.mkdir(parents=True, exist_ok=True)
                if out.exists():
                    try:
                        out.unlink()
                    except OSError:
                        pass
                candidate.replace(out)
                return BuildResult(output_file=out, adapter_name=self.name)

        # Fallback: pick largest executable in release dir
        bins = [p for p in release_dir.iterdir() if p.is_file() and os.access(p, os.X_OK)]
        if not bins:
            raise BuildFailedError("No executable produced in release directory")
        chosen = max(bins, key=lambda p: p.stat().st_size)
        out = options.output_path or (project_root / chosen.name)
        if out.exists():
            try:
                out.unlink()
            except OSError:
                pass
        chosen.replace(out)
        versions = collect_tool_versions([["rustc", "--version"], ["cargo", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=out, adapter_name=self.name, tool_versions=versions)

    def _read_package_name(self, cargo_toml: Path) -> str | None:
        if not cargo_toml.exists():
            return None
        try:
            text = cargo_toml.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return None
        # naive parse of [package] name = "..."
        pkg_section = False
        for line in text.splitlines():
            if line.strip().startswith("["):
                pkg_section = line.strip() == "[package]"
            elif pkg_section:
                m = re.match(r"name\s*=\s*\"([^\"]+)\"", line.strip())
                if m:
                    return m.group(1)
        return None
```

## core_analyzer.py
```
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import List

from logging_utils import Logger
from models import ProjectAnalysis, AnalysisFile, Language, IgnoreRules
from fs_utils import iter_project_files, read_small_text, is_binary_data
from error_types import InvalidInputError


def _detect_languages(root: Path, files: List[Path]) -> List[Language]:
    # Heuristics based on existence of language-specific files
    langs: set[Language] = set()
    names = {p.name.lower() for p in files}
    rels = {str(p.relative_to(root)).lower() for p in files}

    def has_any(*candidates: str) -> bool:
        cset = set(s.lower() for s in candidates)
        return any(n in cset for n in names) or any(any(r.endswith(x) for x in cset) for r in rels)

    if has_any("package.json", "tsconfig.json", "vite.config.ts", "vite.config.js"):
        langs.add(Language.JAVASCRIPT_TYPESCRIPT)
    if has_any("requirements.txt", "pyproject.toml", "setup.py", "poetry.lock"):
        langs.add(Language.PYTHON)
    if has_any("pom.xml", "build.gradle", "build.gradle.kts"):
        langs.add(Language.JAVA)
    if any(str(p).lower().endswith(".csproj") or str(p).lower().endswith(".sln") for p in files):
        langs.add(Language.DOTNET)
    if has_any("go.mod"):
        langs.add(Language.GO)

    # Fallback by extensions
    if not langs:
        for p in files:
            s = str(p).lower()
            if s.endswith((".js", ".ts", ".jsx", ".tsx")):
                langs.add(Language.JAVASCRIPT_TYPESCRIPT)
            elif s.endswith(".py"):
                langs.add(Language.PYTHON)
            elif s.endswith((".java", ".jar")):
                langs.add(Language.JAVA)
            elif s.endswith((".cs", ".fs", ".vb")):
                langs.add(Language.DOTNET)
            elif s.endswith((".go",)):
                langs.add(Language.GO)

    return list(langs) or [Language.UNKNOWN]


def analyze_project(project_input: str, *, ignore: IgnoreRules, logger: Logger, threads: int = 0) -> ProjectAnalysis:
    root = Path(project_input).resolve()
    if not root.exists():
        raise InvalidInputError(f"Project path not found: {root}")
    if not root.is_dir():
        raise InvalidInputError("Project input must be a directory path (Git URLs not yet supported in this build)")

    logger.info(f"Analyzing project: {root}")
    files: List[Path] = list(iter_project_files(root, ignore))
    afiles: List[AnalysisFile] = []
    def inspect(p: Path) -> AnalysisFile | None:
        try:
            size = p.stat().st_size
            with open(p, "rb") as f:
                chunk = f.read(4096)
                is_bin = is_binary_data(chunk)
            return AnalysisFile(path=p, size_bytes=size, is_binary=is_bin)
        except OSError:
            return None

    if threads and threads > 1:
        try:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=threads) as ex:
                for res in ex.map(inspect, files):
                    if res is not None:
                        afiles.append(res)
        except Exception:
            for p in files:
                r = inspect(p)
                if r is not None:
                    afiles.append(r)
    else:
        for p in files:
            r = inspect(p)
            if r is not None:
                afiles.append(r)

    languages = _detect_languages(root, [a.path for a in afiles])
    metadata = {}
    if any(a.path.name == "package.json" for a in afiles):
        metadata["node"] = "true"
    if any(a.path.name == "requirements.txt" for a in afiles):
        metadata["reqs"] = "true"

    return ProjectAnalysis(root_dir=root, languages=languages, files=afiles, metadata=metadata)
```

## sbom_spdx_writer.py
```
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List

from deps_writer import _deps_python, _deps_js, _deps_java, _deps_dotnet, _deps_go, _deps_rust, _deps_cc
from logging_utils import Logger


def generate_spdx(root: Path) -> Dict[str, Any]:
    root = root.resolve()
    deps = {
        "python": _deps_python(root),
        "javascript": _deps_js(root),
        "java": _deps_java(root),
        ".net": _deps_dotnet(root),
        "go": _deps_go(root),
        "rust": _deps_rust(root),
        "c_cpp": _deps_cc(root),
    }
    packages: List[Dict[str, Any]] = []

    spdx_id = 0

    def pkg(name: str, version: str | None, supplier: str | None = None, purl: str | None = None) -> Dict[str, Any]:
        nonlocal spdx_id
        spdx_id += 1
        return {
            "SPDXID": f"SPDXRef-Package-{spdx_id}",
            "name": name,
            "versionInfo": version or "",
            "downloadLocation": "NOASSERTION",
            "supplier": supplier or "NOASSERTION",
            "checksums": [],
            "externalRefs": ([{"referenceType": "purl", "referenceLocator": purl}] if purl else []),
            "licenseConcluded": "NOASSERTION",
            "licenseDeclared": "NOASSERTION",
        }

    # Python
    for spec in deps.get("python", {}).get("requirements.txt", []) or []:
        name = spec
        version = None
        if "==" in spec:
            name, version = spec.split("==", 1)
        packages.append(pkg(name, version, purl=(f"pkg:pypi/{name}@{version}" if version else f"pkg:pypi/{name}")))

    # JavaScript
    pkgjson = deps.get("javascript", {}).get("package.json", {})
    for name, version in (pkgjson.get("dependencies", {}) or {}).items():
        packages.append(pkg(name, version, purl=f"pkg:npm/{name}@{version}"))

    # Java
    for d in deps.get("java", {}).get("pom.xml", []) or []:
        gid = d.get("groupId", "")
        art = d.get("artifactId", "")
        ver = d.get("version", "")
        name = f"{gid}:{art}" if gid else art
        purl = f"pkg:maven/{gid}/{art}@{ver}" if gid and art and ver else None
        packages.append(pkg(name, ver, purl=purl))

    # .NET
    for proj, pkgs in (deps.get(".net", {}) or {}).items():
        for item in pkgs:
            name = item.get("package", "")
            ver = item.get("version", "")
            packages.append(pkg(name, ver, purl=(f"pkg:nuget/{name}@{ver}" if name and ver else None)))

    # Go
    for item in (deps.get("go", {}).get("go.mod", []) or []):
        name = item.get("module", "")
        ver = item.get("version", "")
        packages.append(pkg(name, ver, purl=(f"pkg:golang/{name}@{ver}" if name and ver else None)))

    # Rust
    for item in (deps.get("rust", {}).get("Cargo.lock", []) or []):
        name = item.get("name", "")
        ver = item.get("version", "")
        packages.append(pkg(name, ver, purl=(f"pkg:cargo/{name}@{ver}" if name and ver else None)))

    doc = {
        "spdxVersion": "SPDX-2.3",
        "dataLicense": "CC0-1.0",
        "SPDXID": "SPDXRef-DOCUMENT",
        "name": f"oryon-sbom-{int(time.time())}",
        "documentNamespace": f"http://spdx.org/spdxdocs/oryon-{int(time.time())}",
        "creationInfo": {
            "creators": ["Tool: oryon/0.1.0"],
            "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        },
        "packages": packages,
    }
    return doc


def write_spdx(root: Path, out: Path, *, logger: Logger) -> None:
    doc = generate_spdx(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, indent=2), encoding="utf-8")
    logger.info(f"SBOM (SPDX) written to {out}")
```

## sbom_writer.py
```
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List

from deps_writer import _deps_python, _deps_js, _deps_java, _deps_dotnet, _deps_go, _deps_rust, _deps_cc
from logging_utils import Logger


def generate_cyclonedx(root: Path) -> Dict[str, Any]:
    root = root.resolve()
    deps = {
        "python": _deps_python(root),
        "javascript": _deps_js(root),
        "java": _deps_java(root),
        ".net": _deps_dotnet(root),
        "go": _deps_go(root),
        "rust": _deps_rust(root),
        "c_cpp": _deps_cc(root),
    }
    components: List[Dict[str, Any]] = []

    # Python
    for spec in deps.get("python", {}).get("requirements.txt", []) or []:
        name = spec
        version = None
        if "==" in spec:
            name, version = spec.split("==", 1)
        components.append({
            "type": "library",
            "name": name,
            "version": version or "",
            "purl": f"pkg:pypi/{name}@{version}" if version else f"pkg:pypi/{name}",
        })

    # JavaScript
    pkg = deps.get("javascript", {}).get("package.json", {})
    for name, version in (pkg.get("dependencies", {}) or {}).items():
        components.append({
            "type": "library",
            "name": name,
            "version": version,
            "purl": f"pkg:npm/{name}@{version}",
        })

    # Java (Maven)
    for d in deps.get("java", {}).get("pom.xml", []) or []:
        gid = d.get("groupId", "")
        art = d.get("artifactId", "")
        ver = d.get("version", "")
        name = f"{gid}:{art}" if gid else art
        components.append({
            "type": "library",
            "name": name,
            "version": ver,
            "purl": f"pkg:maven/{gid}/{art}@{ver}" if gid and art and ver else None,
        })

    # .NET
    for proj, pkgs in (deps.get(".net", {}) or {}).items():
        for item in pkgs:
            name = item.get("package", "")
            ver = item.get("version", "")
            components.append({
                "type": "library",
                "name": name,
                "version": ver,
                "purl": f"pkg:nuget/{name}@{ver}" if name and ver else None,
            })

    # Go (best-effort from go.mod lines)
    for item in (deps.get("go", {}).get("go.mod", []) or []):
        name = item.get("module", "")
        ver = item.get("version", "")
        components.append({
            "type": "library",
            "name": name,
            "version": ver,
            "purl": f"pkg:golang/{name}@{ver}" if name and ver else None,
        })

    # Rust from Cargo.lock
    for item in (deps.get("rust", {}).get("Cargo.lock", []) or []):
        name = item.get("name", "")
        ver = item.get("version", "")
        components.append({
            "type": "library",
            "name": name,
            "version": ver,
            "purl": f"pkg:cargo/{name}@{ver}" if name and ver else None,
        })

    bom = {
        "bomFormat": "CycloneDX",
        "specVersion": "1.4",
        "version": 1,
        "metadata": {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "tools": [{"vendor": "oryon", "name": "oryon", "version": "0.1.0"}],
        },
        "components": components,
    }
    return bom


def write_cyclonedx(root: Path, out: Path, *, logger: Logger) -> None:
    bom = generate_cyclonedx(root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(bom, indent=2), encoding="utf-8")
    logger.info(f"SBOM (CycloneDX) written to {out}")
```

## fs_utils.py
```
from __future__ import annotations

import io
import os
from pathlib import Path
from typing import Iterable, Iterator

from models import IgnoreRules


DEFAULT_EXCLUDED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    "dist",
    "build",
    "out",
    "target",
    "vendor",
    "__pycache__",
    ".mypy_cache",
    ".pytest_cache",
    ".idea",
    ".vscode",
    ".venv",
    "venv",
    ".terraform",
}

DEFAULT_EXCLUDED_FILE_GLOBS = [
    "*.min.js",
    "*.map",
    "*.lock",
    "*.log",
    "*.bin",
    "*.obj",
    "*.class",
    "*.dll",
    "*.so",
    "*.dylib",
    "*.zip",
    "*.tar",
    "*.gz",
    "*.7z",
    "*.png",
    "*.jpg",
    "*.jpeg",
    "*.gif",
    "*.svg",
    "*.pdf",
    "*.ttf",
    "*.otf",
]

DEFAULT_SECRET_FILES = [
    ".env",
    ".env.*",
    "*.pem",
    "*.key",
    "id_rsa",
    "id_dsa",
    "*.p12",
    "*.pfx",
    "*secret*",
    "*secrets*",
    "*credential*",
    "*credentials*",
    "*.keystore",
]


def is_binary_data(chunk: bytes) -> bool:
    if not chunk:
        return False
    # Heuristic: presence of NUL byte or high non-text ratio
    if b"\x00" in chunk:
        return True
    text_chars = bytearray({7, 8, 9, 10, 12, 13, 27} | set(range(0x20, 0x100)))
    nontext = chunk.translate(None, text_chars)
    return float(len(nontext)) / float(len(chunk)) > 0.30


def read_small_text(path: Path, max_bytes: int = 64 * 1024) -> str:
    with open(path, "rb") as f:
        data = f.read(max_bytes)
        if is_binary_data(data):
            return ""
        # try utf-8 first then fallback
        try:
            return data.decode("utf-8", errors="replace")
        except Exception:
            return data.decode("latin-1", errors="replace")


def iter_project_files(root: Path, ignore: IgnoreRules) -> Iterator[Path]:
    root = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root):
        d = Path(dirpath)
        rel_dir = d.relative_to(root)

        # mutate dirnames in-place to prune traversal
        pruned = []
        for name in list(dirnames):
            if name.lower() in set(ignore.excluded_dirs):
                pruned.append(name)
        for name in pruned:
            dirnames.remove(name)

        for fname in filenames:
            p = d / fname
            # Avoid following symlinks to prevent escape outside root
            try:
                if p.is_symlink():
                    continue
            except OSError:
                continue
            rel = p.relative_to(root)
            if should_exclude(rel.as_posix(), ignore):
                continue
            yield p


def should_exclude(rel_path_posix: str, ignore: IgnoreRules) -> bool:
    from fnmatch import fnmatch

    # Force-include overrides anything
    for pat in ignore.included_file_globs:
        if fnmatch(rel_path_posix, pat):
            return False

    # Fast secret file path check
    for pat in DEFAULT_SECRET_FILES:
        if fnmatch(rel_path_posix, pat):
            return True

    for pat in ignore.excluded_file_globs:
        if fnmatch(rel_path_posix, pat):
            return True

    for pat in ignore.patterns:
        if not pat or pat.startswith("#"):
            continue
        # treat patterns ending with / as directory patterns
        if pat.endswith("/"):
            if rel_path_posix.startswith(pat[:-1]):
                return True
        else:
            if fnmatch(rel_path_posix, pat):
                return True
    return False
```

## language_adapters/python_adapter.py
```
from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class PythonAdapter:
    name = "python-pyinstaller"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.PYTHON in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        # Try to locate entry point heuristically or use explicit
        if options.entrypoint is not None:
            entry = options.entrypoint
            if not entry.exists():
                raise BuildFailedError(f"Provided entrypoint not found: {entry}")
        py_files = [f.path for f in analysis.files if f.path.suffix == ".py"]
        entry: Optional[Path] = locals().get("entry")
        candidates = [p for p in py_files if p.name == "__main__.py"]
        if candidates:
            entry = candidates[0]
        elif len(py_files) == 1:
            entry = py_files[0]
        elif (project_root / "main.py").exists():
            entry = project_root / "main.py"

        if entry is None:
            raise BuildFailedError("Cannot determine Python entry point (__main__.py or main.py not found, multiple candidates exist)")

        output = options.output_path
        if output is None:
            output = project_root / (project_root.name + (".exe" if os.name == "nt" else ""))

        # PyInstaller command: pyinstaller --onefile -n <name> <entry>
        exe_name = output.stem
        cmd = ["pyinstaller", "--onefile", "--name", exe_name, str(entry)]

        co = ContainerOptions(
            enabled=options.containerize,
            engine=options.container_engine or "docker",
            image=options.container_image,
            network=options.container_network or "none",
        )
        run_tool(cmd, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)

        # PyInstaller places output into dist/<name>[.exe]
        produced = project_root / "dist" / (exe_name + (".exe" if os.name == "nt" else ""))
        if not produced.exists():
            raise BuildFailedError(f"Expected PyInstaller output not found: {produced}")

        # Move/rename to desired output path
        if output != produced:
            output.parent.mkdir(parents=True, exist_ok=True)
            try:
                if output.exists():
                    output.unlink()
            except OSError:
                pass
            produced.replace(output)
        versions = collect_tool_versions([["pyinstaller", "--version"], ["python3", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=output, adapter_name=self.name, tool_versions=versions)
```

## config_loader.py
```
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from logging_utils import Logger


def _parse_minimal_yaml(text: str) -> Dict[str, Any]:
    data: Dict[str, Any] = {}
    current_list_key: str | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("-") and current_list_key:
            item = line[1:].strip()
            data.setdefault(current_list_key, []).append(_coerce_scalar(item))
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "" or val == "|" or val == ">":
                # start of block or list to follow
                current_list_key = key
                if current_list_key not in data:
                    data[current_list_key] = []
            else:
                current_list_key = None
                if val.startswith("["):
                    try:
                        data[key] = json.loads(val)
                    except Exception:
                        data[key] = val
                else:
                    data[key] = _coerce_scalar(val)
    return data


def _coerce_scalar(val: str):
    l = val.lower()
    if l in ("true", "false"):
        return l == "true"
    if l in ("null", "none"):
        return None
    # quoted string
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    # int
    try:
        return int(val)
    except ValueError:
        pass
    # float
    try:
        return float(val)
    except ValueError:
        pass
    return val


def load_config(project_root: Path, config_path: str | None, *, logger: Logger, profile: str | None = None) -> dict:
    # Determine config file
    candidates: list[Path] = []
    if config_path:
        candidates.append(Path(config_path))
    else:
        for name in ("oryon.yml", "oryon.yaml", "oryon.json"):
            p = project_root / name
            if p.exists():
                candidates.append(p)
                break

    if not candidates:
        return {}

    p = candidates[0]
    try:
        text = p.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        logger.warn(f"Config file unreadable: {p}")
        return {}

    try:
        if p.suffix.lower() == ".json":
            cfg = json.loads(text)
        else:
            cfg = _parse_minimal_yaml(text)
        if not isinstance(cfg, dict):
            return {}
        # Merge profile if specified
        if profile and isinstance(cfg.get("profiles"), dict):
            pr = cfg["profiles"].get(profile)
            if isinstance(pr, dict):
                merged = dict(cfg)
                merged.update(pr)
                return merged
        return cfg
    except Exception as e:
        logger.warn(f"Failed to parse config file {p}: {e}")
        return {}
```

## language_adapters/dotnet_adapter.py
```
from __future__ import annotations

import os
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class DotNetAdapter:
    name = ".net-single-file"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.DOTNET in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name + (".exe" if os.name == "nt" else "")))
        out.parent.mkdir(parents=True, exist_ok=True)

        # Find a .csproj file
        csprojs = list(project_root.glob("**/*.csproj"))
        if not csprojs:
            raise BuildFailedError("No .csproj found for .NET build")
        csproj = csprojs[0]

        # dotnet publish -c Release /p:PublishSingleFile=true /p:IncludeAllContentForSelfExtract=true -o <dir>
        outdir = project_root / ".oryon" / "dotnet_out"
        outdir.mkdir(parents=True, exist_ok=True)
        args = [
            "dotnet",
            "publish",
            str(csproj),
            "-c",
            "Release",
            "/p:PublishSingleFile=true",
            "/p:IncludeAllContentForSelfExtract=true",
            "-o",
            str(outdir),
        ]
        # Optional trimming/self-contained via config
        if options.extra.get("dotnet_trim"):
            args.append("/p:PublishTrimmed=true")
            # warn: may break reflection-heavy apps; user-controlled
        if options.extra.get("dotnet_self_contained"):
            args.append("/p:SelfContained=true")
        if options.target:
            args.extend(["-r", options.target])
        co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
        run_tool(args, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)

        # Find produced single file
        candidates = list(outdir.glob("*"))
        # Prefer files with executable extensions or no extension
        if not candidates:
            raise BuildFailedError("No output produced by dotnet publish")
        # Choose largest file as likely single-file bundle
        chosen = max(candidates, key=lambda p: p.stat().st_size)
        if out.exists():
            try:
                out.unlink()
            except OSError:
                pass
        chosen.replace(out)
        versions = collect_tool_versions([["dotnet", "--version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=out, adapter_name=self.name, tool_versions=versions)
```

## cache_utils.py
```
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Dict

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions


def _hash_str(h: hashlib._hashlib.HASH, s: str) -> None:  # type: ignore[attr-defined]
    h.update(s.encode("utf-8", errors="ignore"))


def compute_project_fingerprint(analysis: ProjectAnalysis) -> str:
    h = hashlib.sha256()
    _hash_str(h, str(analysis.root_dir))
    for lang in sorted(l.value for l in analysis.languages):
        _hash_str(h, lang)
    for af in sorted(analysis.files, key=lambda a: a.path.as_posix()):
        p = af.path
        try:
            st = p.stat()
            _hash_str(h, p.as_posix())
            _hash_str(h, str(st.st_size))
            _hash_str(h, str(int(st.st_mtime)))
        except OSError:
            continue
    return h.hexdigest()


def compute_build_fingerprint(analysis: ProjectAnalysis, options: BuildOptions, adapter_name: str) -> str:
    h = hashlib.sha256()
    _hash_str(h, compute_project_fingerprint(analysis))
    _hash_str(h, adapter_name)
    for s in [
        options.target or "",
        options.platform or "",
        options.arch or "",
        str(options.entrypoint or ""),
        str(options.containerize),
        options.container_engine or "",
        options.container_image or "",
        options.container_network or "",
    ]:
        _hash_str(h, s)
    # consider extra config minimally (keys only)
    for k in sorted((options.extra or {}).keys()):
        _hash_str(h, f"extra:{k}")
    return h.hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _cache_path(root: Path) -> Path:
    return root / ".oryon" / "cache.json"


def load_cache(root: Path) -> Dict[str, Any]:
    p = _cache_path(root)
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_cache(root: Path, data: Dict[str, Any]) -> None:
    p = _cache_path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")


def get_cached_entry(cache: Dict[str, Any], adapter_name: str, output_path: Path) -> Dict[str, Any] | None:
    ent = cache.get(adapter_name)
    if not ent:
        return None
    if ent.get("output") != str(output_path):
        return None
    return ent


def set_cached_entry(cache: Dict[str, Any], adapter_name: str, output_path: Path, fingerprint: str, artifact_sha: str) -> None:
    cache[adapter_name] = {
        "output": str(output_path),
        "fingerprint": fingerprint,
        "artifact_sha256": artifact_sha,
    }
```

## prompt_writer.py
```
from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from logging_utils import Logger
from models import ProjectAnalysis, SummaryOptions
from fs_utils import read_small_text, should_exclude


SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA|EC|DSA)? ?PRIVATE KEY-----[\s\S]*?-----END .*?PRIVATE KEY-----", re.MULTILINE),
    re.compile(r"(?i)api[_-]?key\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}['\"]?"),
    re.compile(r"(?i)secret\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}['\"]?"),
    re.compile(r"(?i)password\s*[:=]\s*['\"][^'\"]+['\"]"),
    re.compile(r"AKIA[0-9A-Z]{16}"),  # AWS Access Key ID
    re.compile(r"ghp_[A-Za-z0-9]{36}"),  # GitHub token
    re.compile(r"github_pat_[A-Za-z0-9_]{82}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),  # Slack tokens
    re.compile(r"(?i)(DefaultEndpointsProtocol|AccountKey|AccountName)=[^;\n]+"),  # Azure conn strings
]


def redact_secrets(text: str) -> str:
    redacted = text
    for pat in SECRET_PATTERNS:
        redacted = pat.sub("<REDACTED>", redacted)
    return redacted


def write_project_summary(analysis: ProjectAnalysis, options: SummaryOptions, *, logger: Logger) -> None:
    logger.info("Generating project summary…")
    root = analysis.root_dir
    lines: list[str] = []
    lines.append(f"Project: {root.name}")
    langs = ", ".join(l.value for l in analysis.languages)
    lines.append(f"Languages: {langs or 'unknown'}")
    lines.append("")
    lines.append("File Tree (sanitized):")

    # Tree
    for af in sorted(analysis.files, key=lambda a: a.path.as_posix()):
        rel = af.path.relative_to(root)
        parts = rel.parts
        indent = "  " * (len(parts) - 1)
        lines.append(f"{indent}- {parts[-1]}")

    lines.append("")
    lines.append("Important Files (snippets):")

    max_files = options.max_files
    max_bytes_per_file = options.max_bytes_per_file
    count = 0
    for af in sorted(analysis.files, key=lambda a: a.size_bytes, reverse=True):
        if count >= max_files:
            break
        # Skip binary
        if af.is_binary:
            continue
        rel = af.path.relative_to(root).as_posix()
        snippet = read_small_text(af.path, max_bytes=max_bytes_per_file)
        if not snippet:
            continue
        snippet = redact_secrets(snippet)
        lines.append("")
        lines.append(f"## {rel}")
        lines.append("```")
        lines.append(snippet.strip())
        lines.append("```")
        count += 1

    content = "\n".join(lines)

    if options.output_path:
        options.output_path.parent.mkdir(parents=True, exist_ok=True)
        options.output_path.write_text(content, encoding="utf-8")
    else:
        logger.info("\n" + content)
```

## exec_runner.py
```
from __future__ import annotations

import os
import shlex
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from command_runner import run_command, CommandResult, which
from error_types import BuildFailedError
from logging_utils import Logger


@dataclass
class ContainerOptions:
    enabled: bool = False
    engine: str = "docker"  # docker|podman
    image: str | None = None
    network: str = "none"  # none|bridge|host


def _sanitize_env(env: dict[str, str]) -> dict[str, str]:
    keep = {"PATH", "HOME", "USER", "SHELL", "TMP", "TEMP"}
    deny_keys = [
        "TOKEN",
        "SECRET",
        "PASSWORD",
        "AWS_",
        "GITHUB",
        "AZURE",
        "GOOGLE",
        "GCLOUD",
        "DOCKER_",
        "KUBE",
        "SSH_",
    ]
    out = {}
    for k, v in env.items():
        if k in keep:
            out[k] = v
            continue
        up = k.upper()
        if any(up.startswith(prefix) or (prefix in up) for prefix in deny_keys):
            continue
        # default: drop
    return out


def run_tool(args: Sequence[str], *, cwd: Path | None, timeout: int, env: dict[str, str] | None, logger: Logger, container: ContainerOptions | None = None, sanitize_env: bool = True) -> CommandResult:
    base_env = env if env is not None else os.environ.copy()
    env_used = _sanitize_env(base_env) if sanitize_env else base_env
    if not container or not container.enabled:
        return run_command(args, cwd=cwd, timeout=timeout, env=env_used, logger=logger)

    if not container.image:
        raise BuildFailedError("Container mode enabled but no --container-image provided")

    engine = container.engine or "docker"
    if which(engine) is None:
        raise BuildFailedError(f"Container engine '{engine}' not found in PATH")

    workdir = cwd or Path.cwd()
    # Map workspace into /workspace
    bind_src = str(workdir.resolve())
    bind_dst = "/workspace"
    # Compose container command
    network_args: list[str] = []
    if container.network:
        if engine == "docker":
            network_args = ["--network", container.network]
        elif engine == "podman":
            # podman uses same flag name
            network_args = ["--network", container.network]

    tool_cmd = " ".join(shlex.quote(a) for a in args)
    inner = ["/bin/sh", "-lc", tool_cmd]
    cargs = [engine, "run", "--rm", "-t"] + network_args + [
        "-v",
        f"{bind_src}:{bind_dst}",
        "-w",
        bind_dst,
        container.image,
    ] + inner

    # Minimal environment (inherit only safe subset)
    env2 = env_used
    return run_command(cargs, cwd=workdir, timeout=timeout, env=env2, logger=logger)
```

## manifest_writer.py
```
from __future__ import annotations

import json
import platform
import time
from pathlib import Path
import hashlib

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult
from git_utils import repo_info


def write_manifest(analysis: ProjectAnalysis, result: BuildResult | list[BuildResult], options: BuildOptions, *, logger: Logger) -> None:
    if not options.manifest_out:
        return
    def serialize_result(r: BuildResult):
        return {
            "adapter": r.adapter_name,
            "output": str(r.output_file),
            "tools": r.tool_versions,
        }

    results = [result] if isinstance(result, BuildResult) else result
    # Hash outputs
    outputs = []
    for r in results:
        try:
            p = Path(r.output_file)
            h = hashlib.sha256()
            with open(p, 'rb') as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b''):
                    h.update(chunk)
            outputs.append({
                "path": str(p),
                "size": p.stat().st_size,
                "sha256": h.hexdigest(),
                "adapter": r.adapter_name,
                "tools": r.tool_versions,
            })
        except Exception:
            outputs.append({
                "path": str(r.output_file),
                "adapter": r.adapter_name,
                "tools": r.tool_versions,
            })

    data = {
        "timestamp": int(time.time()),
        "system": {
            "platform": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
        },
        "project": {
            "root": str(analysis.root_dir),
            "languages": [l.value for l in analysis.languages],
            "files": len(analysis.files),
            "git": repo_info(analysis.root_dir, logger),
        },
        "build": {
            "artifacts": outputs,
            "target": options.target,
            "platform": options.platform,
            "arch": options.arch,
            "containerized": bool(options.containerize),
            "container_engine": options.container_engine,
            "container_image": options.container_image,
            "network": options.container_network,
            "timeout": options.timeout_seconds,
        },
    }
    out = options.manifest_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    logger.info(f"Manifest written to {out}")
```

## models.py
```
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Sequence, Optional, Dict, List, Any


class Language(Enum):
    UNKNOWN = "unknown"
    JAVASCRIPT_TYPESCRIPT = "javascript_typescript"
    PYTHON = "python"
    JAVA = "java"
    DOTNET = ".net"
    GO = "go"


@dataclass
class AnalysisFile:
    path: Path
    size_bytes: int
    is_binary: bool


@dataclass
class ProjectAnalysis:
    root_dir: Path
    languages: List[Language]
    files: List[AnalysisFile]
    metadata: Dict[str, str] = field(default_factory=dict)

    def pretty(self) -> str:
        langs = ", ".join(l.value for l in self.languages) or Language.UNKNOWN.value
        files_count = len(self.files)
        md = ", ".join(f"{k}={v}" for k, v in self.metadata.items())
        return f"root={self.root_dir} | langs=[{langs}] | files={files_count} | {md}"


@dataclass
class BuildOptions:
    output_path: Optional[Path] = None
    target: Optional[str] = None
    platform: Optional[str] = None
    arch: Optional[str] = None
    timeout_seconds: int = 1800
    dry_run: bool = False
    entrypoint: Optional[Path] = None
    accept_risk: bool = False
    threads: int = 0
    # Containerization
    containerize: bool = False
    container_engine: Optional[str] = None
    container_image: Optional[str] = None
    container_network: Optional[str] = None
    # Manifest
    manifest_out: Optional[Path] = None
    extra: Dict[str, Any] = field(default_factory=dict)
    # Multi-build
    multi: bool = False
    output_dir: Optional[Path] = None
    # Env sanitization
    sanitize_env: bool = True
    # Cache
    use_cache: bool = False


@dataclass
class BuildResult:
    output_file: Path
    adapter_name: str
    tool_versions: Dict[str, str] = field(default_factory=dict)


@dataclass
class SummaryOptions:
    output_path: Optional[Path] = None
    max_files: int = 200
    max_bytes_per_file: int = 16 * 1024


@dataclass
class IgnoreRules:
    root_dir: Path
    patterns: List[str] = field(default_factory=list)
    # Fast-exclude directories normalized to lowercase names
    excluded_dirs: List[str] = field(default_factory=list)
    excluded_file_globs: List[str] = field(default_factory=list)
    included_file_globs: List[str] = field(default_factory=list)
```

## ignore_rules.py
```
from __future__ import annotations

from pathlib import Path
from typing import List

from logging_utils import Logger
from models import IgnoreRules
from fs_utils import DEFAULT_EXCLUDED_DIRS, DEFAULT_EXCLUDED_FILE_GLOBS


DEFAULT_GITIGNORE_LIKE = [
    "# Default Oryon excludes",
    "*.pyc",
    "*.pyo",
    "*.pyd",
    "*.swp",
    "*.swo",
    "*.tmp",
    "*.bak",
    "*.old",
    "coverage/",
]


def _read_lines(path: Path) -> List[str]:
    try:
        return path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except Exception:
        return []


def load_ignore_rules(project_input: str, *, extra_file: str | None, extra_patterns: List[str] | None, logger: Logger, include_patterns: List[str] | None = None) -> IgnoreRules:
    # If a Git URL is given, ignore rules will be set after clone; for now assume path
    root = Path(project_input).resolve()
    patterns: List[str] = []

    gitignore = root / ".gitignore"
    secignore = root / ".secignore"
    oryonignore = root / ".oryonignore"
    bundleignore = root / ".bundleignore"
    if gitignore.exists():
        logger.debug("Loading .gitignore")
        patterns.extend(_read_lines(gitignore))
    if secignore.exists():
        logger.debug("Loading .secignore")
        patterns.extend(_read_lines(secignore))
    if oryonignore.exists():
        logger.debug("Loading .oryonignore")
        patterns.extend(_read_lines(oryonignore))
    if bundleignore.exists():
        logger.debug("Loading .bundleignore")
        patterns.extend(_read_lines(bundleignore))

    patterns.extend(DEFAULT_GITIGNORE_LIKE)

    if extra_file:
        p = Path(extra_file)
        if p.exists():
            logger.debug(f"Loading extra exclude file: {p}")
            patterns.extend(_read_lines(p))
        else:
            logger.warn(f"Exclude file not found: {p}")

    if extra_patterns:
        patterns.extend([p for p in extra_patterns if p])

    return IgnoreRules(
        root_dir=root,
        patterns=patterns,
        excluded_dirs=list(sorted(DEFAULT_EXCLUDED_DIRS)),
        excluded_file_globs=list(sorted(DEFAULT_EXCLUDED_FILE_GLOBS)),
        included_file_globs=[p for p in (include_patterns or []) if p],
    )
```

## doctor.py
```
from __future__ import annotations

from pathlib import Path
from typing import List

from logging_utils import Logger
from models import ProjectAnalysis, Language
from command_runner import which


def check_prereqs(analysis: ProjectAnalysis, *, logger: Logger) -> str:
    lines: List[str] = []
    lines.append(f"Project: {analysis.root_dir}")
    langs = ", ".join(l.value for l in analysis.languages)
    lines.append(f"Detected languages: {langs or 'unknown'}")
    lines.append("")

    # Map language to required tools
    checks = []
    if Language.PYTHON in analysis.languages:
        checks.append(("python", ["python3", "pyinstaller"]))
    if Language.JAVASCRIPT_TYPESCRIPT in analysis.languages:
        checks.append(("javascript_typescript", ["esbuild", "bun", "npx", "node"]))
    if Language.JAVA in analysis.languages:
        checks.append(("java", ["java", "mvn", "gradle"]))
    if Language.DOTNET in analysis.languages:
        checks.append((".net", ["dotnet"]))
    if Language.GO in analysis.languages:
        checks.append(("go", ["go"]))

    if any(str(f.path).endswith(('.rs', 'Cargo.toml')) for f in analysis.files):
        checks.append(("rust", ["cargo", "rustc"]))
    if any(str(f.path).endswith(('.c', '.cc', '.cpp', '.cxx', 'CMakeLists.txt', 'Makefile')) for f in analysis.files):
        checks.append(("c_cpp", ["cmake", "make", "gcc", "g++", "clang++"]))

    for name, tools in checks:
        lines.append(f"[{name}] toolchain:")
        for t in tools:
            p = which(t)
            status = "OK" if p else "MISSING"
            lines.append(f"  - {t:10} : {status} {('('+p+')') if p else ''}")
        lines.append("")

    lines.append("Tips:")
    lines.append("- You can use containerized builds to avoid local installs: --containerize --container-image <image>.")
    lines.append("- For Java shrink: install ProGuard and set java_proguard_config or java_proguard_auto in config.")
    lines.append("- Use --accept-risk to acknowledge toolchains may run project scripts/plugins.")

    return "\n".join(lines)
```

## docs/containers.md
```
Oryon Containerized Builds
==========================

Run builds in isolated containers for stronger security and reproducibility.

General Usage
- Enable: `--containerize --container-engine docker --container-image <image>`
- Network: `--container-network none|bridge|host` (default: `none`)
- Volumes: Oryon mounts the project at `/workspace` and sets that as working dir.

Suggested Images
- Python (PyInstaller):
  - Base: `python:3.12-slim`
  - Layers: `apt-get update && apt-get install -y build-essential patchelf && pip install --no-cache-dir pyinstaller`
- Node/JS (esbuild):
  - Base: `node:20-alpine`
  - Layers: `npm i -g esbuild` (or include Bun: `curl -fsSL https://bun.sh/install | bash`)
- Java (Maven/Gradle):
  - Base: `maven:3.9-eclipse-temurin-21` or `gradle:8.10-jdk21`
  - Optional shrinker: add ProGuard to PATH as needed.
- .NET:
  - Base: `mcr.microsoft.com/dotnet/sdk:8.0`
  - Optional: set RID via `--target` (e.g., `linux-x64`).
- Go:
  - Base: `golang:1.22-alpine`
- Rust:
  - Base: `rust:1.80-slim`
- C/C++:
  - Base: `debian:stable-slim`
  - Layers: `apt-get update && apt-get install -y cmake make gcc g++ clang`

Example Dockerfiles
- Python + PyInstaller
```
FROM python:3.12-slim
RUN apt-get update && apt-get install -y build-essential patchelf \
    && pip install --no-cache-dir pyinstaller \
    && rm -rf /var/lib/apt/lists/*
```

- Node + esbuild
```
FROM node:20-alpine
RUN npm i -g esbuild
```

- Java + Maven
```
FROM maven:3.9-eclipse-temurin-21
```

- .NET SDK
```
FROM mcr.microsoft.com/dotnet/sdk:8.0
```

- Go
```
FROM golang:1.22-alpine
```

- Rust
```
FROM rust:1.80-slim
```

- C/C++
```
FROM debian:stable-slim
RUN apt-get update && apt-get install -y cmake make gcc g++ clang && rm -rf /var/lib/apt/lists/*
```

Tips
- Keep images minimal; cache dependencies where possible.
- Use `--container-network none` for safest builds; switch to `bridge` if the toolchain requires network.
- Pin versions for reproducibility.
```

## git_utils.py
```
from __future__ import annotations

import hashlib
import os
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path

from command_runner import run_command, which
from error_types import InvalidInputError
from logging_utils import Logger


GIT_URL_RE = re.compile(r"^(git@|https?://|ssh://).*")


@dataclass
class RepoCheckout:
    path: Path
    should_cleanup: bool


def is_git_url(s: str) -> bool:
    return bool(GIT_URL_RE.match(s)) or s.endswith(".git")


def checkout_repo(url: str, *, base_tmp: Path, logger: Logger) -> RepoCheckout:
    if which("git") is None:
        raise InvalidInputError("git tool not found in PATH, cannot clone repository URL")
    base_tmp.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
    dest = base_tmp / f"repo_{h}"
    if dest.exists():
        shutil.rmtree(dest, ignore_errors=True)
    run_command(["git", "clone", "--depth", "1", url, str(dest)], cwd=base_tmp, timeout=600, env=os.environ.copy(), logger=logger)
    return RepoCheckout(path=dest, should_cleanup=True)


def repo_info(path: Path, logger: Logger) -> dict:
    info = {}
    if which("git") is None:
        return info
    try:
        r1 = run_command(["git", "rev-parse", "HEAD"], cwd=path, timeout=10, env=os.environ.copy(), logger=logger)
        info["commit"] = r1.stdout.strip()
    except Exception:
        pass
    try:
        r2 = run_command(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=path, timeout=10, env=os.environ.copy(), logger=logger)
        info["branch"] = r2.stdout.strip()
    except Exception:
        pass
    try:
        r3 = run_command(["git", "config", "--get", "remote.origin.url"], cwd=path, timeout=10, env=os.environ.copy(), logger=logger)
        info["remote"] = r3.stdout.strip()
    except Exception:
        pass
    return info
```

## command_runner.py
```
from __future__ import annotations

import os
import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, Optional

from error_types import BuildFailedError, ToolNotFoundError
from logging_utils import Logger


@dataclass
class CommandResult:
    returncode: int
    stdout: str
    stderr: str


def which(cmd: str) -> Optional[str]:
    for path in os.environ.get("PATH", "").split(os.pathsep):
        full = Path(path) / cmd
        if os.name == "nt":
            candidates = [full, full.with_suffix(".exe"), full.with_suffix(".cmd"), full.with_suffix(".bat")]
        else:
            candidates = [full]
        for c in candidates:
            if c.exists() and os.access(c, os.X_OK):
                return str(c)
    return None


def run_command(args: Sequence[str], *, cwd: Path | None, timeout: int, env: dict[str, str] | None, logger: Logger) -> CommandResult:
    if not args:
        raise ValueError("args must not be empty")

    exe = args[0]
    if which(exe) is None:
        raise ToolNotFoundError(f"Required tool not found in PATH: {exe}")

    cmd_str = " ".join(shlex.quote(a) for a in args)
    logger.info(f"$ {cmd_str}")
    try:
        proc = subprocess.run(
            args,
            cwd=str(cwd) if cwd else None,
            env=env,
            timeout=timeout,
            capture_output=True,
            text=True,
            check=False,
        )
    except subprocess.TimeoutExpired as e:
        raise BuildFailedError(f"Command timed out after {timeout}s: {cmd_str}") from e

    if proc.returncode != 0:
        raise BuildFailedError(f"Command failed ({proc.returncode}): {cmd_str}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")

    return CommandResult(returncode=proc.returncode, stdout=proc.stdout, stderr=proc.stderr)
```

## language_adapters/go_adapter.py
```
from __future__ import annotations

import os
from pathlib import Path

from command_runner import which
from exec_runner import run_tool, ContainerOptions
from tooling_info import collect_tool_versions
from error_types import BuildFailedError
from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult, Language


class GoAdapter:
    name = "go-build"

    def can_handle(self, analysis: ProjectAnalysis) -> bool:
        return Language.GO in analysis.languages

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:
        project_root = analysis.root_dir
        out = options.output_path or (project_root / (project_root.name))
        out.parent.mkdir(parents=True, exist_ok=True)

        args = ["go", "build", "-o", str(out)]
        co = ContainerOptions(enabled=options.containerize, engine=options.container_engine or "docker", image=options.container_image, network=options.container_network or "none")
        run_tool(args, cwd=project_root, timeout=options.timeout_seconds, env=os.environ.copy(), logger=logger, container=co, sanitize_env=options.sanitize_env)

        if not out.exists():
            raise BuildFailedError("go build reported success but output file was not found")
        versions = collect_tool_versions([["go", "version"]], cwd=project_root, timeout=options.timeout_seconds, container=co, logger=logger)
        return BuildResult(output_file=out, adapter_name=self.name, tool_versions=versions)
```

## logging_utils.py
```
from __future__ import annotations

import sys
import datetime as _dt
from enum import IntEnum


class LogLevel(IntEnum):
    DEBUG = 10
    INFO = 20
    WARN = 30
    ERROR = 40


class Logger:
    def __init__(self, *, level: LogLevel = LogLevel.INFO, log_file: str | None = None) -> None:
        self.level = level
        self._log_path = log_file

    def _log(self, level: LogLevel, msg: str) -> None:
        if level < self.level:
            return
        ts = _dt.datetime.now().strftime("%H:%M:%S")
        level_name = {
            LogLevel.DEBUG: "DEBUG",
            LogLevel.INFO: "INFO",
            LogLevel.WARN: "WARN",
            LogLevel.ERROR: "ERROR",
        }[level]
        line = f"[{ts}] {level_name} | {msg}"
        stream = sys.stderr if level >= LogLevel.WARN else sys.stdout
        print(line, file=stream)
        if self._log_path:
            try:
                with open(self._log_path, "a", encoding="utf-8") as f:
                    f.write(line + "\n")
            except Exception:
                pass

    def debug(self, msg: str) -> None:
        self._log(LogLevel.DEBUG, msg)

    def info(self, msg: str) -> None:
        self._log(LogLevel.INFO, msg)

    def warn(self, msg: str) -> None:
        self._log(LogLevel.WARN, msg)

    def error(self, msg: str) -> None:
        self._log(LogLevel.ERROR, msg)
```

## tooling_info.py
```
from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, List

from exec_runner import run_tool, ContainerOptions
from logging_utils import Logger


def collect_tool_versions(commands: List[List[str]], *, cwd: Path, timeout: int, container: ContainerOptions, logger: Logger) -> Dict[str, str]:
    versions: Dict[str, str] = {}
    for cmd in commands:
        try:
            res = run_tool(cmd, cwd=cwd, timeout=timeout, env=None, logger=logger, container=container)
            out = (res.stdout or res.stderr or "").strip().splitlines()
            ver_line = out[0] if out else ""
            versions[cmd[0]] = ver_line
        except Exception:
            # Ignore on failure; do best-effort collection
            continue
    return versions
```

## utils.py
```
from __future__ import annotations

import shutil
from pathlib import Path

from logging_utils import Logger


def remove_oryon_dirs(root: Path, *, deep: bool, logger: Logger) -> None:
    base = root / ".oryon"
    if not base.exists():
        return
    targets = [
        base / "tmp",
        base / "cache.json",
        base / "artifacts",
        base / "cmake_build",
        base / "dotnet_out",
    ]
    if deep:
        targets.append(base)
    for t in targets:
        try:
            if t.is_dir():
                shutil.rmtree(t, ignore_errors=True)
            elif t.exists():
                t.unlink()
        except Exception:
            pass
```

## docs/example-oryon.yml
```
# Example Oryon config (minimal YAML subset)

# Build hints
target: win-x64
platform: browser
arch: x64
timeout: 1800
threads: 4

# Entrypoint for Python/JS projects
entry: src/main.py

# Containerized build
containerize: false
container_engine: docker
container_image: myorg/oryon-build:latest
container_network: none

# Manifest output
manifest_out: build/manifest.json

# Java/.NET specific knobs
java_maven_skip_tests: true
java_gradle_task: shadowJar
dotnet_trim: false
dotnet_self_contained: false

# Excludes (extra, on top of .gitignore/.oryonignore/.bundleignore/.secignore)
exclude:
  - "*.log"
  - "*.tmp"
  - "node_modules/"
```

## language_adapters/base.py
```
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from logging_utils import Logger
from models import ProjectAnalysis, BuildOptions, BuildResult


@dataclass
class LanguageAdapter:
    name: str

    def can_handle(self, analysis: ProjectAnalysis) -> bool:  # pragma: no cover
        raise NotImplementedError

    def build(self, analysis: ProjectAnalysis, options: BuildOptions, *, logger: Logger) -> BuildResult:  # pragma: no cover
        raise NotImplementedError
```

## language_adapters/__init__.py
```
from .base import LanguageAdapter
from .python_adapter import PythonAdapter
from .js_ts_adapter import JSTypescriptAdapter
from .java_adapter import JavaAdapter
from .dotnet_adapter import DotNetAdapter
from .go_adapter import GoAdapter
from .rust_adapter import RustAdapter
from .cc_adapter import CCppAdapter

__all__ = [
    "LanguageAdapter",
    "PythonAdapter",
    "JSTypescriptAdapter",
    "JavaAdapter",
    "DotNetAdapter",
    "GoAdapter",
    "RustAdapter",
    "CCppAdapter",
]
```

## pyproject.toml
```
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "oryon"
version = "0.1.0"
description = "Oryon – Universal Single-File Builder CLI"
requires-python = ">=3.10"
authors = [{ name = "Oryon Project" }]
readme = "README.md"
classifiers = [
  "Programming Language :: Python :: 3",
  "License :: OSI Approved :: MIT License",
  "Operating System :: OS Independent",
]

[project.scripts]
oryon = "main:main"
```

## error_types.py
```
class OryonError(Exception):
    """Base class for user-facing errors in Oryon."""


class ToolNotFoundError(OryonError):
    pass


class InvalidInputError(OryonError):
    pass


class BuildFailedError(OryonError):
    pass
```

## __main__.py
```
from main import main

if __name__ == "__main__":
    raise SystemExit(main())
```

## __init__.py
```
__all__ = ["main"]
```