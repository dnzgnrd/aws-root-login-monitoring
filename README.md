AWS Root Login İzleme Sistemi

Genel Bakış



AWS Root Login İzleme Sistemi, kritik AWS hesap giriş olaylarını tespit etmek ve gerçek zamanlı güvenlik bildirimleri oluşturmak amacıyla geliştirilmiş bir güvenlik izleme projesidir.



Sistem, AWS CloudTrail, EventBridge, Lambda ve SNS servislerini kullanarak giriş aktivitelerini izler ve Root hesap girişleri tespit edildiğinde yöneticilere anlık bildirim gönderir.



Bu proje, sunucusuz (serverless) AWS servisleri kullanılarak oluşturulmuş olay güdümlü (event-driven) bir güvenlik izleme mimarisini göstermektedir.





Özellikler

AWS Root hesap giriş aktivitelerini tespit eder.

Giriş olaylarını AWS CloudTrail üzerinden izler.

EventBridge ile olayları filtreler ve yönlendirir.

AWS Lambda ile olayları işler.

Amazon SNS aracılığıyla gerçek zamanlı e-posta bildirimleri gönderir.

Bildirimlerde aşağıdaki bilgiler yer alır:

Giriş sonucu

Kullanıcı tipi

Kaynak IP adresi

MFA durumu

Hesap numarası

AWS bölgesi (Region)

Olay zamanı



Mimari

AWS Console Login

&#x20;       │

&#x20;       ▼

&#x20;  AWS CloudTrail

&#x20;       │

&#x20;       ▼

&#x20;Amazon EventBridge

&#x20;       │

&#x20;       ▼

&#x20;   AWS Lambda

&#x20;       │

&#x20;       ▼

&#x20;   Amazon SNS

&#x20;       │

&#x20;       ▼

&#x20;  Email Alert





Kullanılan AWS Servisleri

AWS CloudTrail



AWS hesap giriş olaylarını toplar ve kaydeder.



Amazon EventBridge



CloudTrail tarafından oluşturulan olayları filtreler ve ilgili aksiyonları tetikler.



AWS Lambda



Giriş olaylarını işler ve güvenlik bildirimlerini oluşturur.



Amazon SNS



E-posta bildirimlerini abonelere gönderir.





Olay Tespiti

Root Giriş Tespiti:



Sistem, AWS Root hesabı ile yapılan girişleri izler ve Root hesap kullanıldığında güvenlik bildirimi oluşturur.





Başarısız Root Giriş Tespiti:



Sistem ayrıca başarısız Root giriş denemelerini tespit ederek şüpheli kimlik doğrulama aktiviteleri hakkında bildirim oluşturabilir.





Lambda İşleme Süreci



Lambda fonksiyonu CloudTrail olaylarından aşağıdaki bilgileri çıkarır:



Giriş durumu

Kullanıcı tipi

Kullanıcı adı

Kaynak IP adresi

MFA kullanımı

Bölge (Region)

AWS Hesap Numarası

Olay zamanı



Olay işlendiğinde Lambda, SNS konusuna (topic) formatlanmış bir bildirim gönderir.





Güvenlik Faydaları



Bu proje aşağıdaki güvenlik avantajlarını sağlar:



Root hesap kullanımına görünürlük kazandırır.

Şüpheli giriş aktivitelerinin tespit edilmesine yardımcı olur.

Gerçek zamanlı güvenlik bildirimleri üretir.

Olay müdahalesi ve inceleme süreçlerini destekler.





Kazanımlar



Bu proje kapsamında aşağıdaki AWS güvenlik konuları uygulanmış ve öğrenilmiştir:



AWS CloudTrail log yönetimi

Olay güdümlü mimariler

Amazon EventBridge olay filtreleme

AWS Lambda ile sunucusuz otomasyon

Amazon SNS bildirim sistemleri

AWS hesap güvenliği izleme

Root hesap güvenliği en iyi uygulamaları





\## Gelecekteki Geliştirmeler



Bu proje temel bir AWS güvenlik izleme sistemi olarak tasarlanmıştır. Gerçek üretim ortamlarında aşağıdaki geliştirmeler yapılabilir:



\### Multi-Region İzleme



Mevcut yapı ağırlıklı olarak belirli bir AWS bölgesindeki (Region) olayları izlemektedir.



Gelecekte:



\* CloudTrail Multi-Region olarak yapılandırılabilir.

\* Tüm AWS bölgelerindeki giriş olayları merkezi olarak izlenebilir.

\* Bölge değiştirerek gerçekleştirilen giriş denemeleri tespit edilebilir.



\### Root Hesap Aktivitelerinin İzlenmesi



Şu an sistem temel olarak Root hesap girişlerini izlemektedir.



Gelecekte:



\* Root hesap ile gerçekleştirilen API çağrıları izlenebilir.

\* Kritik işlemler için ek alarm mekanizmaları oluşturulabilir.



Örnek kritik aktiviteler:



\* S3 Bucket silme

\* IAM Policy değiştirme

\* IAM kullanıcı oluşturma veya silme

\* MFA ayarlarının değiştirilmesi

\* CloudTrail kapatma girişimleri



\### Merkezi Log Yönetimi



\* Güvenlik olayları DynamoDB veya Amazon S3 üzerinde saklanabilir.

\* Uzun dönem olay analizi gerçekleştirilebilir.

\* Güvenlik incelemeleri için geçmiş kayıtlar tutulabilir.



\### Gelişmiş Bildirim Mekanizmaları



\* Slack entegrasyonu

\* Discord entegrasyonu

\* Microsoft Teams entegrasyonu



eklenebilir.



\### Anomali ve Tehdit Tespiti



\* Olağandışı IP adreslerinden yapılan girişler

\* Farklı ülkelerden gelen erişimler

\* Kısa sürede çok sayıda başarısız giriş denemesi



gibi olaylar için gelişmiş alarm mekanizmaları geliştirilebilir.







Geliştirici



Bu proje; bulut güvenliği, olay güdümlü mimariler ve sunucusuz otomasyon teknolojilerini öğrenmek amacıyla geliştirilmiş uygulamalı bir AWS Güvenlik İzleme projesidir.







