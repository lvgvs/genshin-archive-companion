# Genshin Archive Companion

[English](README.md)

> [!NOTE]
> Yapay zeka kodlama asistanlarıyla geliştirildi. Bu skill'i kullanan bir asistan da talimatları atlayabilir veya yanlış formül kullanabilir. Bir öneriye güvenmeden önce dayandığı varsayımları kontrol et.

[Genshin Archive](https://github.com/lvgvs/genshin-archive) için tamamlayıcı bir yapay zeka skill'i. Asistanın arşivdeki hesap verilerini kullanarak Genshin Impact takımlarını, build'lerini ve ekipmanını değerlendirmesi, yatırım planı önermesi için çalışma kuralları içerir.

## Neler yapar?

- Genshin Archive MCP'sinden soruyla ilgili karakterleri, build'leri, geçmişi, etiketleri ve ekipmanı okuyup kayıt tarihlerini ve veri kapsamını kontrol eder.
- Yeni farm önermeden önce eldeki parçaları karşılaştırır. Takımların aynı ekipmana ihtiyaç duyup duymadığını kontrol eder.
- Seviye ve yetenek planlarken malzemelerini ve yükseltme maliyetlerini Genshin Archive'dan okur. Atılacak parça önermeden önce artifact kilitlerine bakar.
- Asistanın hesapları kodla yapmasını, formülleri de karaktere ve soruya göre seçmesini ister.
- Mevcut sonuçları, belirsiz geliştirmeleri ve en iyi ihtimali ayrı değerlendirir.
- Hedeflerini, harcama sınırlarını ve spoiler tercihlerini esas alır. Gereken bir bilgi eksikse sana sorar.
- Favoriler gibi karakter gruplarını Archive'daki etiketlerinden okur. Kalıcı bir gruptan söz edersen karakteri uygun bir etikete eklemeyi ya da açıklamalı yeni bir etiket açmayı önerir.
- Etiket değişikliğinden önce MCP'de gereken aracın olup olmadığına bakar, değişikliği sen onaylayınca yapar ve sonucu tekrar okuyup doğrular.

Paket, skill talimatları, boş bir tercih profili şablonu, şema ve çevrimdışı testler içerir. Genshin Archive bağlantısını ve asistanın araçlarını sen kurarsın. Pakette oyun dosyası, scanner veya hazır hasar hesaplayıcı yoktur. Genshin Archive'ı kurmaz ya da değiştirmez.

## Gereksinimler

Kullandığın yapay zeka istemcisi `SKILL.md` ile referans dosyalarını okuyabilmeli ve Genshin Archive MCP'sini çağırabilmeli. Hesaplar için Python sandbox'ı veya terminal gibi bir kod çalıştırma aracı gerekir. Oyun mekaniklerine dayanan önerilerde web araştırması ya da senin sağladığın güncel kaynaklar da gerekir.

Codex, Claude Code, Antigravity ve Hermes'in belgelerinde belirtilen skill yolları [istemci kurulumunda](references/clients.md) yer alır. Bir kullanıcı Codex'te yeni sohbette tercih okumayı, kayıt izni sınırlarını ve MCP verileriyle hesaplamayı denedi. Diğer senaryolar ve istemciler henüz denenmedi. Talimatlar Hermes'e özel araç adlarına bağlı kalmadan gereken yetenekleri tarif eder.

Kod çalıştırma yoksa asistan sayıları kendisi hesaplamadan kaynaklı bilgi ve nitel öneri sunmalı. MCP yoksa gereken veriyi veya dışa aktarım dosyasını istemeli, bu dosyayı da tarihli bir kaynak olarak belirtmeli.

## Kurulum

1. Genshin Archive MCP'sini yapay zeka istemcinin bağlantı ayarlarından bağla. Endpoint ve kimlik doğrulama için Genshin Archive'ın [asistan kurulumu](https://github.com/lvgvs/genshin-archive/blob/main/README.tr.md#asistan-kurulumu) bölümünü izle. Kimlik bilgilerini sohbete veya bu depoya koyma.
2. İstemcin depo indirip yerel dosya yazabiliyorsa skill'i sohbetten kurmasını isteyebilirsin: “https://github.com/lvgvs/genshin-archive-companion adresindeki skill'i referansları ve kaynak dosyalarıyla birlikte tam haliyle bu istemcinin doğru skill klasörüne kur. Kurulan dosyaları doğrula ve kullanmak için yeni sohbet açmam gerekip gerekmediğini söyle.” Kurulum, istemcinin araçlarına ve izinlerine bağlıdır. İstersen belgelerinde anlatılan kurulum yöntemini de kullanabilirsin. `SKILL.md`, `references/` ve `resources/` birlikte kalmalı. İstemcin skill klasörlerini desteklemiyorsa bu dosyaları talimat veya dosya ekleme yöntemiyle ver.
3. Hesaplar için kod çalıştırmayı, gerektiğinde de web araştırmasını aç. Araçları açmadan önce izinlerini incele.
4. Asistandan hesabını MCP üzerinden belirlemesini iste. Değişiklik istemeden önce salt okunur bir build veya etiket sorgusuyla başla.

Hermes'in arka plandaki self-improvement ve curator işlemleri zamanla kurulu talimatları değiştirebilir. Kaynaktan kurduğun sürümün aynı kalmasını istiyorsan skill'i kilitleyebilirsin. Ayrıntılar [Hermes kilitleme notunda](references/clients.md#hermes-skill-lock).

Örnek istek:

> Genshin Archive Companion'ı kullan. Hesabımı MCP'den belirle, ilgili build'i ve kaynak tarihini oku. Sahip olduğum ekipmanla iyileştirme öner. Gereken hesapları kodla yap. Ben istemeden etiketleri değiştirme veya veriyi yenileme.

Skill İngilizce yazılmıştır. Asistan senin dilinde yanıt vermeli. Eksik bir hedef, tercih veya hesap bilgisi cevabı değiştiriyorsa yalnız bunu sormalı. Baştan bütün bir anket doldurman gerekmez.

## Sohbetler arası kalıcılık

Asistan, izin verdiğinde kalıcı tercihlerini çalıştığı makinedeki `~/.genshin-archive-companion/` klasöründe ayrı bir `profile.json` dosyasına kaydeder. İsteğe bağlı `GENSHIN_COMPANION_HOME` ortam değişkeniyle başka bir mutlak klasör seçebilirsin. Dosyanın nasıl okunup güncelleneceği [profil protokolünde](references/persistence.md) yazılıdır.

Asistan her yeni kullanımda önceki sohbete güvenmek yerine kayıtlı tercihleri okur. Profil oluşturmadan önce izin ister, yalnız onayladığın tercihleri kaydeder ve bilinmeyen alanları boş bırakır. Hesaba özel tercihler ayrı tutulur. Build, envanter ve karakter grupları Archive'da kalır. Profil yalnızca istediğin ama henüz sahip olmadığın karakterleri tutar, çünkü bunlar etiketlenemez.

Codex, Claude Code ve Antigravity aynı klasöre erişebiliyorsa ortak profil kullanabilir. Ayrı bilgisayarlar, WSL, container'lar ve bulut oturumları dosyaları kendiliğinden paylaşmaz. Dosyaya erişim reddedilirse asistan tercihlerin yalnız o sohbette kullanılabileceğini açıklamalı.

Güncellemelerin profili ezmemesi ve dosyanın Git'e girmemesi için profili kurulu skill'in ve kaynak deponun dışında tut. Paketi kurmak oyuncu profili oluşturmaz, istemci ayarlarını değiştirmez veya MCP'yi otomatik bağlamaz. İzinle ekleyebileceğin yönlendirmeler [istemci kurulumunda](references/clients.md) anlatılır.

Tercih kaydetmeyi, yeni sohbette okumayı, değiştirmeyi ve istemciler arasında paylaşmayı [istemci kabul listesiyle](tests/manual-clients.md) dene. Çevrimdışı testler, yapay zeka istemcisinin talimatlara uyduğunu kanıtlamaz.

## MCP güncellemeleri

Asistan, bağlı sunucunun güncel araç açıklamalarını ve parametre şemalarını kontrol eder. Referanstaki araç adları başlangıç noktasıdır. Sunucu yeni bir işlem sunuyorsa ve sen yetki verdiysen kullanılabilir. Araç adları veya verilerin anlamı değiştiğinde skill'i güncellemek gerekebilir.

Yeni araç tanımlarının ne zaman yükleneceğini istemcin belirler. Genshin Archive'ı güncellemek, açık sohbetin bunları yüklediğini kanıtlamaz. Skill kendisini veya uygulamayı güncellemez.

## Gizlilik ve sınırlar

Asistan yalnız sorduğun soru için gereken veriyi çekmeli. Değişen hesap kayıtlarını Archive'da, onayladığın kalıcı tercihleri kişisel profilde tut. Bu profili Git'e ekleme veya kurulum klasöründe saklama.

Yapay zeka istemcin araç sonuçlarını model sağlayıcısına gönderebilir. Genshin Archive'ı kendin barındırman bütün sohbeti yerel hale getirmez. Hesap verilerini paylaşmadan önce istemcinin ve sağlayıcının veri politikasını kontrol et. Token, parola ve çerezleri istemlere, üretilen script'lere, loglara veya depoya eklenen dosyalara koyma.

Arşiv kayıtları eski veya eksik olabilir. Envanter içe aktarımlarıyla karakter kayıtları farklı tarihleri yansıtabilir. Eksik alan sıfır yerine bilinmeyen bir değer olabilir. Arşivde görünmeyen bir eşyaya da sahip olabilirsin.

Kod sorunsuz çalışırken yanlış formül kullanabilir. Skill en iyi build'i, farm sonucunu veya endgame başarısını garanti etmez. Araç izinlerinden istemci ve sunucu sorumludur. Talimatlar oyunu kontrol etme, hesap verisini otomatik değiştirme, dosya içe aktarma veya uygulama geliştirme yetkisi vermez.

## Dosyalar

- `SKILL.md`: temel iş akışı ve sınırlar.
- `references/mcp-data.md`: hesap seçimi, veri yorumlama ve yetkilendirilmiş yazma işlemleri.
- `references/analysis.md`: hesaplar, ekipman, takımlar ve yatırım kararları.
- `references/persistence.md`: profilin saklanması, izin ve güncellemeler.
- `references/clients.md`: istemci kurulumu ve doğrulama durumu.
- `resources/profile.example.json`, `resources/profile.schema.json`: boş profil şablonu ve şema.
- `tests/`: çevrimdışı kontroller ve elle uygulanacak istemci kabul listesi. Oyun formüllerini test etmez.
- `NOTICE`: köken ve atıf bilgileri.
- `LICENSE`: MIT koşulları.

## Geliştirme

Depo kökünden Python 3.9 veya daha yenisiyle çevrimdışı kontrolleri çalıştır:

```sh
python3 -m unittest discover -s tests -v
```

İki README'yi birlikte güncelle. Kişisel hesap verilerini, sabit karakter formüllerini ve istemci kimlik bilgilerini pakete ekleme. Bu depoyu güncellemek ayrı kurulmuş kişisel skill'leri güncellemez.

## Lisans

MIT. [LICENSE](LICENSE) ve [NOTICE](NOTICE) dosyalarına bak. Bu topluluk projesinin HoYoverse ile bağlantısı veya HoYoverse onayı yoktur.
