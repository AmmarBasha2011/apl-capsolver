Last updated: 2026-12-08

# مكتبة capsolver للغة APL

مكتبة capsolver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `capsolver`.

## التثبيت

```
عمار مكتبة تحميل capsolver
```

أو من داخل مشروعك:

```apl
استورد capsolver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `capsolver`، فلازم تكون متسطبة:

```
pip install capsolver
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كابسولفير_ابي_ريكويستور_API_ريكويستور` | `capsolver.api_requestor.APIRequestor` | دالة |
| `كابسولفير_ابي_ريكويستور_API_ريكويستور_ريكويست` | `capsolver.api_requestor.APIRequestor.request` | دالة |
| `كابسولفير_ابي_ريكويستور_API_ريكويستور_ريكويست_راو` | `capsolver.api_requestor.APIRequestor.request_raw` | دالة |
| `كابسولفير_ابي_ريكويستور_API_ريكويستور_ريكويست_هيديرس` | `capsolver.api_requestor.APIRequestor.request_headers` | دالة |
| `كابسولفير_ابي_ريكويستور_API_ريكويستور_هاندل_خطأ_ريسبونس` | `capsolver.api_requestor.APIRequestor.handle_error_response` | دالة |
| `كابسولفير_تشيك_تشيك_ريكابتشا` | `capsolver.check.check_recaptcha` | دالة |
| `كابسولفير_تشيك_تشيك_فونكابتشا` | `capsolver.check.check_funcaptcha` | دالة |
| `كابسولفير_تشيك_تشيك_متكابتشا` | `capsolver.check.check_mtcaptcha` | دالة |
| `كابسولفير_تشيك_تشيك_هكابتشا` | `capsolver.check.check_hcaptcha` | دالة |
| `كابسولفير_تشيك_كابتشا_باسيك_تشيك` | `capsolver.check.captcha_basic_check` | دالة |
| `كابسولفير_تشيك_كلاسفيكاتيون_تشيك` | `capsolver.check.classfication_check` | دالة |
| `كابسولفير_خطأ_API_خطأ` | `capsolver.error.APIError` | دالة |
| `كابسولفير_خطأ_اوثينتيكاتيون_خطأ` | `capsolver.error.AuthenticationError` | دالة |
| `كابسولفير_خطأ_سيرفيك_ونافيلابل_خطأ` | `capsolver.error.ServiceUnavailableError` | دالة |
| `كابسولفير_خطأ_كابسولفير_خطأ` | `capsolver.error.CapsolverError` | دالة |
| `كابسولفير_خطأ_معدل_حد_خطأ` | `capsolver.error.RateLimitError` | دالة |
| `كابسولفير_خطأ_مهلة` | `capsolver.error.Timeout` | دالة |
| `كابسولفير_خطأ_ونكنون_خطأ` | `capsolver.error.UnknownError` | دالة |
| `كابسولفير_خطأ_ينسوفيسينت_كريديت_خطأ` | `capsolver.error.InsufficientCreditError` | دالة |
| `كابسولفير_خطأ_ينفاليد_ريكويست_خطأ` | `capsolver.error.InvalidRequestError` | دالة |
| `كابسولفير_خطأ_ينكومبليت_جوب_خطأ` | `capsolver.error.IncompleteJobError` | دالة |
| `كابسولفير_كابسولفير_كابسولفير` | `capsolver.capsolver.Capsolver` | دالة |
| `كابسولفير_كابسولفير_كابسولفير_بالانك` | `capsolver.capsolver.Capsolver.balance` | دالة |
| `كابسولفير_كابسولفير_كابسولفير_بوست_تاسك` | `capsolver.capsolver.Capsolver.postTask` | دالة |
| `كابسولفير_كابسولفير_كابسولفير_جلب_تاسك` | `capsolver.capsolver.Capsolver.getTask` | دالة |
| `كابسولفير_كابسولفير_كابسولفير_سولف` | `capsolver.capsolver.Capsolver.solve` | دالة |
| `كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت` | `capsolver.capsolver_object.CapsolverObject` | دالة |
| `كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_إلى_قاموس` | `capsolver.capsolver_object.CapsolverObject.to_dict` | دالة |
| `كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_إلى_قاموس_ريكورسيف` | `capsolver.capsolver_object.CapsolverObject.to_dict_recursive` | دالة |
| `كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_ابي_أساس` | `capsolver.capsolver_object.CapsolverObject.api_base` | دالة |
| `كابسولفير_كابسولفير_وبجيكت_كابسولفير_وبجيكت_ريكويست` | `capsolver.capsolver_object.CapsolverObject.request` | دالة |
| `كابسولفير_ابي_ريكويستور_MAX_كونيكتيون_ريتريس` | `capsolver.api_requestor.MAX_CONNECTION_RETRIES` | ثابت |
| `كابسولفير_ابي_ريكويستور_مهلة_SECS` | `capsolver.api_requestor.TIMEOUT_SECS` | ثابت |
