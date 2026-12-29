Last updated: 2026-12-02

# مكتبة speech_recognition للغة APL

التعرف على الكلام. كلمات عربية للغة APL تلف حزمة Python الحقيقية `speech_recognition`.

## التثبيت

```
عمار مكتبة تحميل speech_recognition
```

أو من داخل مشروعك:

```apl
استورد speech_recognition
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `speech_recognition`، فلازم تكون متسطبة:

```
pip install SpeechRecognition
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 100، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيتش_اوديو_اوديو_بيانات` | `speech_recognition.audio.AudioData` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_جلب_راو_بيانات` | `speech_recognition.audio.AudioData.get_raw_data` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_جلب_سيجمينت` | `speech_recognition.audio.AudioData.get_segment` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_جلب_فلاك_بيانات` | `speech_recognition.audio.AudioData.get_flac_data` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_جلب_واف_بيانات` | `speech_recognition.audio.AudioData.get_wav_data` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_جلب_يف_بيانات` | `speech_recognition.audio.AudioData.get_aiff_data` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_فروم_ملف` | `speech_recognition.audio.AudioData.from_file` | دالة |
| `سبيتش_اوديو_اوديو_بيانات_قسّم` | `speech_recognition.audio.AudioData.split` | دالة |
| `سبيتش_اوديو_جلب_فلاك_كونفيرتير` | `speech_recognition.audio.get_flac_converter` | دالة |
| `سبيتش_اوديو_ساورك` | `speech_recognition.AudioSource` | دالة |
| `سبيتش_اوديو_شوتيل_وهيتش` | `speech_recognition.audio.shutil_which` | دالة |
| `سبيتش_اوديو_ملف` | `speech_recognition.AudioFile` | دالة |
| `سبيتش_بورتابل_ناميد_تيمبوراري_ملف` | `speech_recognition.PortableNamedTemporaryFile` | دالة |
| `سبيتش_بورتابل_ناميد_تيمبوراري_ملف_اكتب` | `speech_recognition.PortableNamedTemporaryFile.write` | دالة |
| `سبيتش_بورتابل_ناميد_تيمبوراري_ملف_فلوش` | `speech_recognition.PortableNamedTemporaryFile.flush` | دالة |
| `سبيتش_بورتابل_ناميد_تيمبوراري_ملف_وريتيلينيس` | `speech_recognition.PortableNamedTemporaryFile.writelines` | دالة |
| `سبيتش_ريكوجنيز_ابي` | `speech_recognition.recognize_api` | دالة |
| `سبيتش_ريكوجنيزير` | `speech_recognition.Recognizer` | دالة |
| `سبيتش_ريكوجنيزير_ادجوست_فور_امبينت_نويس` | `speech_recognition.Recognizer.adjust_for_ambient_noise` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_ابي` | `speech_recognition.Recognizer.recognize_api` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_ازور` | `speech_recognition.Recognizer.recognize_azure` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_اسيمبلي` | `speech_recognition.Recognizer.recognize_assemblyai` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_امازون` | `speech_recognition.Recognizer.recognize_amazon` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_تينسورفلو` | `speech_recognition.Recognizer.recognize_tensorflow` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_جروق` | `speech_recognition.Recognizer.recognize_groq` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_جوجل` | `speech_recognition.Recognizer.recognize_google` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_جوجل_كلاود` | `speech_recognition.Recognizer.recognize_google_cloud` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_سفينكس` | `speech_recognition.Recognizer.recognize_sphinx` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_فاستير_وهيسبير` | `speech_recognition.Recognizer.recognize_faster_whisper` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_فوسك` | `speech_recognition.Recognizer.recognize_vosk` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_كوهير_ابي` | `speech_recognition.Recognizer.recognize_cohere_api` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_ليكس` | `speech_recognition.Recognizer.recognize_lex` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_نيمو` | `speech_recognition.Recognizer.recognize_nemo` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_هاونديفي` | `speech_recognition.Recognizer.recognize_houndify` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_وبيني` | `speech_recognition.Recognizer.recognize_openai` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_وهيسبير` | `speech_recognition.Recognizer.recognize_whisper` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_ويت` | `speech_recognition.Recognizer.recognize_wit` | دالة |
| `سبيتش_ريكوجنيزير_ريكوجنيز_يبم` | `speech_recognition.Recognizer.recognize_ibm` | دالة |
| `سبيتش_ريكوجنيزير_ريكورد` | `speech_recognition.Recognizer.record` | دالة |
| `سبيتش_ريكوجنيزير_سنوبوي_انتظار_فور_هوت_كلمة` | `speech_recognition.Recognizer.snowboy_wait_for_hot_word` | دالة |
| `سبيتش_ريكوجنيزير_ليستين` | `speech_recognition.Recognizer.listen` | دالة |
| `سبيتش_ريكوجنيزير_ليستين_ين_باكجراوند` | `speech_recognition.Recognizer.listen_in_background` | دالة |
| `سبيتش_ريكوجنيزيرس_بوكيتسفينكس_ريكوجنيز` | `speech_recognition.recognizers.pocketsphinx.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_إنشاء_ريكويست_بويلدير` | `speech_recognition.recognizers.google.create_request_builder` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_التيرناتيف` | `speech_recognition.recognizers.google.Alternative` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير` | `speech_recognition.recognizers.google.OutputParser` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير_بارس` | `speech_recognition.recognizers.google.OutputParser.parse` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير_جد_بيست_هيبوثيسيس` | `speech_recognition.recognizers.google.OutputParser.find_best_hypothesis` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير_كونفيرت_إلى_نتيجة` | `speech_recognition.recognizers.google.OutputParser.convert_to_result` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_جوجل_ريسبونس` | `speech_recognition.recognizers.google.GoogleResponse` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكوجنيز_ليجاسي` | `speech_recognition.recognizers.google.recognize_legacy` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير` | `speech_recognition.recognizers.google.RequestBuilder` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_إلى_كونفيرت_معدل` | `speech_recognition.recognizers.google.RequestBuilder.to_convert_rate` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد` | `speech_recognition.recognizers.google.RequestBuilder.build` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد_بيانات` | `speech_recognition.recognizers.google.RequestBuilder.build_data` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد_هيديرس` | `speech_recognition.recognizers.google.RequestBuilder.build_headers` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد_ورل` | `speech_recognition.recognizers.google.RequestBuilder.build_url` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_كلاود_جوجل_كلاود_ريكوجنيزير_باراميتيرس` | `speech_recognition.recognizers.google_cloud.GoogleCloudRecognizerParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_كلاود_جوجل_كلاود_سبيتش_V_1_باراميتيرس` | `speech_recognition.recognizers.google_cloud.GoogleCloudSpeechV1Parameters` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_كلاود_ريكوجنيز` | `speech_recognition.recognizers.google_cloud.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_نتيجة` | `speech_recognition.recognizers.google.Result` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_وبتين_ترانسكريبتيون` | `speech_recognition.recognizers.google.obtain_transcription` | دالة |
| `سبيتش_ريكوجنيزيرس_فوسك_ريكوجنيز` | `speech_recognition.recognizers.vosk.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_فوسك_فوسك_ريسبونس` | `speech_recognition.recognizers.vosk.VoskResponse` | دالة |
| `سبيتش_ريكوجنيزيرس_كوهير_ابي_ريكوجنيز` | `speech_recognition.recognizers.cohere_api.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_نيمو_ريكوجنيز` | `speech_recognition.recognizers.nemo.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_ابي_أساس_افتح_AI_كومباتيبل_ريكوجنيزير` | `speech_recognition.recognizers.whisper_api.base.OpenAICompatibleRecognizer` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_ابي_أساس_افتح_AI_كومباتيبل_ريكوجنيزير_ريكوجنيز` | `speech_recognition.recognizers.whisper_api.base.OpenAICompatibleRecognizer.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_ابي_جروق_جروق_وبتيونال_باراميتيرس` | `speech_recognition.recognizers.whisper_api.groq.GroqOptionalParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_ابي_جروق_ريكوجنيز` | `speech_recognition.recognizers.whisper_api.groq.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_ابي_وبيني_افتح_AI_وبتيونال_باراميتيرس` | `speech_recognition.recognizers.whisper_api.openai.OpenAIOptionalParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_ابي_وبيني_ريكوجنيز` | `speech_recognition.recognizers.whisper_api.openai.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_ترانسكريب_اوتبوت_أساس` | `speech_recognition.recognizers.whisper_local.base.TranscribeOutputBase` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_ترانسكريبابل` | `speech_recognition.recognizers.whisper_local.base.Transcribable` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_ترانسكريبابل_ترانسكريب` | `speech_recognition.recognizers.whisper_local.base.Transcribable.transcribe` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_وهيسبير_كومباتيبل_ريكوجنيزير` | `speech_recognition.recognizers.whisper_local.base.WhisperCompatibleRecognizer` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_وهيسبير_كومباتيبل_ريكوجنيزير_ريكوجنيز` | `speech_recognition.recognizers.whisper_local.base.WhisperCompatibleRecognizer.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ترانسكريب_وبتيونال_باراميتيرس` | `speech_recognition.recognizers.whisper_local.faster_whisper.TranscribeOptionalParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ترانسكريبابل_ادابتير` | `speech_recognition.recognizers.whisper_local.faster_whisper.TranscribableAdapter` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ترانسكريبابل_ادابتير_ترانسكريب` | `speech_recognition.recognizers.whisper_local.faster_whisper.TranscribableAdapter.transcribe` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ريكوجنيز` | `speech_recognition.recognizers.whisper_local.faster_whisper.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ينيت_وبتيونال_باراميتيرس` | `speech_recognition.recognizers.whisper_local.faster_whisper.InitOptionalParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ترانسكريب_وبتيونال_باراميتيرس` | `speech_recognition.recognizers.whisper_local.whisper.TranscribeOptionalParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ترانسكريبابل_ادابتير` | `speech_recognition.recognizers.whisper_local.whisper.TranscribableAdapter` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ترانسكريبابل_ادابتير_ترانسكريب` | `speech_recognition.recognizers.whisper_local.whisper.TranscribableAdapter.transcribe` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_حمّل_موديل_وبتيونال_باراميتيرس` | `speech_recognition.recognizers.whisper_local.whisper.LoadModelOptionalParameters` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ريكوجنيز` | `speech_recognition.recognizers.whisper_local.whisper.recognize` | دالة |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_سيجمينت` | `speech_recognition.recognizers.whisper_local.whisper.Segment` | دالة |
| `سبيتش_كلي_دونلود_فوسك_موديل` | `speech_recognition.cli.download_vosk_model` | دالة |
| `سبيتش_كلي_مين` | `speech_recognition.cli.main` | دالة |
| `سبيتش_ميكروفون` | `speech_recognition.Microphone` | دالة |
| `سبيتش_ميكروفون_جلب_بياوديو` | `speech_recognition.Microphone.get_pyaudio` | دالة |
| `سبيتش_ميكروفون_قائمة_ميكروفون_ناميس` | `speech_recognition.Microphone.list_microphone_names` | دالة |
| `سبيتش_ميكروفون_قائمة_وركينج_ميكروفونيس` | `speech_recognition.Microphone.list_working_microphones` | دالة |
| `سبيتش_يكسيبتيونس_انتظار_مهلة_خطأ` | `speech_recognition.exceptions.WaitTimeoutError` | دالة |
| `سبيتش_يكسيبتيونس_ترانسكريبتيون_فيليد` | `speech_recognition.exceptions.TranscriptionFailed` | دالة |
| `سبيتش_يكسيبتيونس_ترانسكريبتيون_نوت_ريدي` | `speech_recognition.exceptions.TranscriptionNotReady` | دالة |
| `سبيتش_يكسيبتيونس_ريكويست_خطأ` | `speech_recognition.exceptions.RequestError` | دالة |
| `سبيتش_يكسيبتيونس_سيتوب_خطأ` | `speech_recognition.exceptions.SetupError` | دالة |
| `سبيتش_يكسيبتيونس_ونكنون_قيمة_خطأ` | `speech_recognition.exceptions.UnknownValueError` | دالة |
| `سبيتش_ريكوجنيزيرس_جوجل_كلاود_TYPE_تشيكينج` | `speech_recognition.recognizers.google_cloud.TYPE_CHECKING` | ثابت |
| `سبيتش_ريكوجنيزيرس_جوجل_يندبوينت` | `speech_recognition.recognizers.google.ENDPOINT` | ثابت |
| `سبيتش_ريكوجنيزيرس_فوسك_TYPE_تشيكينج` | `speech_recognition.recognizers.vosk.TYPE_CHECKING` | ثابت |
| `سبيتش_ريكوجنيزيرس_نيمو_TYPE_تشيكينج` | `speech_recognition.recognizers.nemo.TYPE_CHECKING` | ثابت |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_TYPE_تشيكينج` | `speech_recognition.recognizers.whisper_local.base.TYPE_CHECKING` | ثابت |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_TYPE_تشيكينج` | `speech_recognition.recognizers.whisper_local.faster_whisper.TYPE_CHECKING` | ثابت |
| `سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_TYPE_تشيكينج` | `speech_recognition.recognizers.whisper_local.whisper.TYPE_CHECKING` | ثابت |
