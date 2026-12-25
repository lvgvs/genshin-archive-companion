# Genshin Archive Companion

[English](README.md)

[Genshin Archive](https://github.com/lvgvs/genshin-archive) için tamamlayıcı bir yapay zeka skill'i. Asistanın arşivdeki hesap verilerini kullanarak Genshin Impact takım, build, ekipman ve yatırım sorularını yanıtlamasına yönelik çalışma kuralları içerir.

> [!NOTE]
> Hermes Agent üzerinden GPT-6.1 Sol'un yapay zeka desteğiyle geliştirildi. Talimatlar asistanın çalışma biçimini iyileştirebilir ancak her kurala uymasını veya oyun hesaplarını doğru yapmasını garanti etmez.

## Neler yapar?

- Bağlı Genshin Archive MCP'sinden soruyla ilgili karakter, build, geçmiş, etiket ve ekipman verilerini okur.
- Veriyi güncel veya eksiksiz kabul etmeden önce kaynağını, tarihini ve envanter kapsamını kontrol eder.
- Yeni farm önermeden önce eldeki ekipmanı karşılaştırır, takımların ortak ekipman ihtiyacını kontrol eder, mevcut sonuçlarla belirsiz geliştirmeleri ayırır.
- Türetilen sayılar için kod çalıştırmayı, hesap modeli için de karaktere ve soruya uygun yöntem seçmeyi zorunlu tutar.
- Hazır bir oyuncu profili varsaymak yerine senin hedeflerini, harcama sınırlarını, sevdiğin karakterleri, dilini ve spoiler tercihlerini esas alır.
- Yalnız açıkça istediğin ve bağlı sunucunun desteklediği etiket işlemlerine izin verir. İşlem sonrasında sonucu tekrar okutarak doğrulatır.

Paket, Markdown talimatlarından, boş bir kişisel profil şablonu/şemasından ve paket kontrol testlerinden oluşur. Hesap veritabanı, oyun dosyası, scanner, hazır hasar hesaplayıcı veya MCP sunucusu içermez. Genshin Archive'ı kurmaz veya değiştirmez.

## Gereksinimler

`SKILL.md` ile referans dosyalarını okuyabilen ve Genshin Archive MCP'sini çağırabilen bir yapay zeka ortamı kullan. Sayısal analiz için Python sandbox'ı veya terminal gibi bir kod çalıştırma aracı da gerekir. Oyun mekaniklerine dayanan öneriler için web araştırması ya da senin sağladığın güncel kaynaklar gerekir.

Talimatlar Hermes'e özel araç adları yerine gerekli yetenekleri tarif eder. Bu, taşınabilir bir tasarım tercihidir; her yapay zeka istemcisinde test edildiği anlamına gelmez. Codex, Claude Code ve Antigravity kurulum yolları [istemci kurulumunda](references/clients.md) yer alır. Belgelenmiş skill desteği ile yeni sohbetlerde gerçek çalışma testi farklıdır; gerçek istemci kabul testleri henüz bekliyor.

Kod çalıştırma yoksa asistan türetilmiş sayılar yerine kaynaklı bilgileri ve nitel önerileri sunmalı. MCP yoksa eksik bağlantıyı açıklayıp açıkça sağladığın bir dışa aktarım dosyasını veya gerekli bilgileri istemeli. Dışa aktarım dosyasını canlı arşiv bağlantısı gibi sunmamalı.

## Kurulum

1. Genshin Archive'ı kurup MCP'sini kullandığın yapay zeka ortamının desteklediği bağlantı ayarlarından bağla. Endpoint ve kimlik doğrulama için uygulamanın güncel belgelerini izle. Kimlik bilgilerini sohbete veya bu depoya yapıştırma.
2. Bu depoyu indir; `SKILL.md`, `references/` ve `resources/` klasörlerini birlikte tut. Ortamın skill klasörlerini destekliyorsa kendi belgelerindeki kurulum yöntemiyle klasörü ekle. Desteklemiyorsa dosyaları sunduğu talimat/dosya mekanizmasıyla verip gerektiğinde referansları okumasını iste.
3. Hesaplar için kod çalıştırmayı, güncel mekaniklerin kontrolü için gerektiğinde web araştırmasını aç. Araçları açmadan önce kodun çalışacağı ortamın izinlerini incele.
4. Asistandan MCP üzerinden erişebildiği profilleri listelemesini ve kullanmak istediğin hesabı belirlemesini iste. Değişiklik istemeden önce salt okunur bir build veya etiket sorgusunu dene.

İlk istek için örnek:

> Genshin Archive Companion'ı kullan. Hesabımı MCP'den belirle, ilgili build'i ve kaynak tarihini oku, sahip olduğum ekipmanla iyileştirme öner. Gereken hesapları kodla yap. Ben istemeden etiketleri değiştirme veya veriyi yenileme.

Skill talimatları İngilizcedir; asistan senin dilinde yanıt vermeli. Karar için gereken hedef, tercih veya hesap bilgisi eldeki veride yoksa varsayım üretmek yerine sana sormalı. Konuyla ilgisiz bir anket doldurmanı istememeli. İki README de aynı kurulumu ve sınırları anlatır.

## Sohbetler arası kalıcılık

Kullanıcı tercihleri ortak skill dosyasına yazılmaz. Ajan her yeni kullanımda [kişisel profil protokolünü](references/persistence.md) izleyip çalıştığı makinedeki `~/.genshin-archive-companion/` klasöründen `profile.json` dosyasını okur. Pakete ait isteğe bağlı `GENSHIN_COMPANION_HOME` ortam değişkeniyle başka bir mutlak klasör seçilebilir. Bu bir dosya protokolüdür; herhangi bir istemcinin yerleşik bellek özelliği değildir.

İlk kullanımda ajan profil oluşturmadan önce izin ister ve yalnız onayladığın kalıcı tercihleri kaydeder. Bilinmeyen alanları boş bırakır, yalnız gerektiğinde sorar. Hesaba özel tercihler ayrıdır; build/envanter verisi Archive’da kalır. Sonraki sohbetlerde skill değiştirilmeden ve eski sohbet sürdürülmeden kayıtlı tercihler okunur.

Codex, Claude Code ve Antigravity, aynı çalışma makinesindeki klasöre erişebiliyorsa aynı dosyayı kullanabilir. Ayrı makineler, WSL, container’lar ve bulut oturumları dosyaları kendiliğinden paylaşmaz. Dosya erişimi reddedilirse kullanım o sohbetle sınırlı kalır; ajan bunu belirtmeli. Skill güncellemeleri kişisel profili ezmemeli. Bu kaynak paketi kurmak gerçek bir oyuncu profili oluşturmaz, istemci ayarlarını değiştirmez veya MCP’yi otomatik bağlamaz.

Desteklenen keşif yolları ve izinle eklenebilen yönlendirmeler için [istemci kurulumuna](references/clients.md) bak. İki bağımsız sohbeti, tercih düzeltmelerini, hesap ayrımını ve istemciler arası okumayı [yeni sohbet kabul testiyle](tests/manual-clients.md) dene. Çevrimdışı testler yapıyı ve JSON davranışını kontrol eder; LLM’in talimatlara uyduğunu kanıtlamaz.

## MCP güncellemeleri

Asistan o an sunulan araç açıklamalarını ve parametre şemalarını incelemeli. Referanstaki araç adları sabit bir özellik listesi değil, başlangıç noktasıdır. Yeni işlemler sunuluyorsa ve yetki verdiysen kullanılabilir. Araç adları veya verilerin anlamı değişirse skill'in güncellenmesi gerekebilir.

Yeni araç tanımlarının yüklenmesi kullandığın ortama bağlıdır. Yalnız uygulamayı güncellemek, açık sohbetin yeni araçları gördüğünü kanıtlamaz. Skill kendisini veya uygulamayı güncellemez.

## Gizlilik ve sınırlar

Yalnız görev için gereken hesap verilerini oku. Değişen hesap kayıtlarını ikinci bir belleğe/veritabanına kopyalamak yerine arşivde tut. Kalıcı tercihler izninle ayrı kişisel profilde tutulur. Oluşturulan profili kaynak depoya veya kurulum klasörüne koyma; Git dışında tut ve yalnız etkin asistanın okumasını istediğin alanları paylaş.

Yapay zeka ortamın araç sonuçlarını model sağlayıcısına gönderebilir. Genshin Archive'ı kendin barındırman, bütün sohbeti tek başına yerel veya gizli hale getirmez. Hesap verilerini paylaşmadan önce ortamın ve sağlayıcının veri politikasını kontrol et. Token, parola ve çerezleri istemlere, üretilen script'lere, loglara veya depoya eklenen dosyalara koyma.

Arşiv verisi eski veya eksik olabilir. Envanter içe aktarımlarıyla karakter kayıtları farklı olabilir. Eksik alanlar otomatik olarak sıfır, görünmeyen eşya da otomatik olarak sahip olmadığın eşya sayılmaz.

Çalıştırılan kod yanlış formül veya varsayım kullanabilir. Bu paket simülatör değildir; en iyi build'i, kesin farm sonucunu veya endgame başarısını garanti etmez. İzinleri teknik olarak uygulayan bir güvenlik katmanı sunmaz; araç erişiminden kullandığın ortam ve sunucu sorumludur. Oyun kontrolü, otomatik hesap değişiklikleri, içe aktarma veya uygulama geliştirme yetkisi vermez.

## Dosyalar

- `SKILL.md`: giriş dosyası, iş akışı ve güvenlik sınırları.
- `references/mcp-data.md`: hesap seçimi, veri yorumlama ve yetkilendirilmiş yazma işlemleri.
- `references/analysis.md`: hesaplama, ekipman, takım ve yatırım kuralları.
- `references/persistence.md`: kişisel profil protokolü, izin ve güvenli güncelleme.
- `references/clients.md`: Codex, Claude Code ve Antigravity kurulumu; belgelenmiş/gerçek çalışma durumu.
- `resources/profile.example.json`, `resources/profile.schema.json`: oyuncu varsayımı içermeyen boş şablon ve şema.
- `tests/`: çevrimdışı paket/profil kontrolleri ve elle uygulanacak istemci kabul listesi; oyun formüllerini test etmez.
- `NOTICE`: köken ve atıf bilgileri.
- `LICENSE`: MIT koşulları.

## Geliştirme

Depo kökünden Python 3.9 veya daha yenisiyle çevrimdışı kontrolleri çalıştır:

```sh
python3 -m unittest discover -s tests -v
```

İki README'yi aynı içerikte tut. Kişisel hesap verisi, sabit karakter formülü veya ortama özel kimlik bilgisi ekleme. Bu paketteki değişiklikler, ayrı kurulmuş kişisel skill'leri güncellemez.

## Lisans

MIT. [LICENSE](LICENSE) ve [NOTICE](NOTICE) dosyalarına bak. Bu topluluk projesinin HoYoverse ile bağlantısı veya HoYoverse onayı yoktur.
