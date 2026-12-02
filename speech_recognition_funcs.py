"""مولّد تلقائياً — مكتبة speech_recognition لـ APL.

التعرف على الكلام.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية speech_recognition، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPEECH_RECOGNITION_FUNCS = {
    "سبيتش_اوديو_اوديو_بيانات": "speech_recognition.audio.AudioData",
    "سبيتش_اوديو_اوديو_بيانات_جلب_راو_بيانات": "speech_recognition.audio.AudioData.get_raw_data",
    "سبيتش_اوديو_اوديو_بيانات_جلب_سيجمينت": "speech_recognition.audio.AudioData.get_segment",
    "سبيتش_اوديو_اوديو_بيانات_جلب_فلاك_بيانات": "speech_recognition.audio.AudioData.get_flac_data",
    "سبيتش_اوديو_اوديو_بيانات_جلب_واف_بيانات": "speech_recognition.audio.AudioData.get_wav_data",
    "سبيتش_اوديو_اوديو_بيانات_جلب_يف_بيانات": "speech_recognition.audio.AudioData.get_aiff_data",
    "سبيتش_اوديو_اوديو_بيانات_فروم_ملف": "speech_recognition.audio.AudioData.from_file",
    "سبيتش_اوديو_اوديو_بيانات_قسّم": "speech_recognition.audio.AudioData.split",
    "سبيتش_اوديو_جلب_فلاك_كونفيرتير": "speech_recognition.audio.get_flac_converter",
    "سبيتش_اوديو_ساورك": "speech_recognition.AudioSource",
    "سبيتش_اوديو_شوتيل_وهيتش": "speech_recognition.audio.shutil_which",
    "سبيتش_اوديو_ملف": "speech_recognition.AudioFile",
    "سبيتش_بورتابل_ناميد_تيمبوراري_ملف": "speech_recognition.PortableNamedTemporaryFile",
    "سبيتش_بورتابل_ناميد_تيمبوراري_ملف_اكتب": "speech_recognition.PortableNamedTemporaryFile.write",
    "سبيتش_بورتابل_ناميد_تيمبوراري_ملف_فلوش": "speech_recognition.PortableNamedTemporaryFile.flush",
    "سبيتش_بورتابل_ناميد_تيمبوراري_ملف_وريتيلينيس": "speech_recognition.PortableNamedTemporaryFile.writelines",
    "سبيتش_ريكوجنيز_ابي": "speech_recognition.recognize_api",
    "سبيتش_ريكوجنيزير": "speech_recognition.Recognizer",
    "سبيتش_ريكوجنيزير_ادجوست_فور_امبينت_نويس": "speech_recognition.Recognizer.adjust_for_ambient_noise",
    "سبيتش_ريكوجنيزير_ريكوجنيز_ابي": "speech_recognition.Recognizer.recognize_api",
    "سبيتش_ريكوجنيزير_ريكوجنيز_ازور": "speech_recognition.Recognizer.recognize_azure",
    "سبيتش_ريكوجنيزير_ريكوجنيز_اسيمبلي": "speech_recognition.Recognizer.recognize_assemblyai",
    "سبيتش_ريكوجنيزير_ريكوجنيز_امازون": "speech_recognition.Recognizer.recognize_amazon",
    "سبيتش_ريكوجنيزير_ريكوجنيز_تينسورفلو": "speech_recognition.Recognizer.recognize_tensorflow",
    "سبيتش_ريكوجنيزير_ريكوجنيز_جروق": "speech_recognition.Recognizer.recognize_groq",
    "سبيتش_ريكوجنيزير_ريكوجنيز_جوجل": "speech_recognition.Recognizer.recognize_google",
    "سبيتش_ريكوجنيزير_ريكوجنيز_جوجل_كلاود": "speech_recognition.Recognizer.recognize_google_cloud",
    "سبيتش_ريكوجنيزير_ريكوجنيز_سفينكس": "speech_recognition.Recognizer.recognize_sphinx",
    "سبيتش_ريكوجنيزير_ريكوجنيز_فاستير_وهيسبير": "speech_recognition.Recognizer.recognize_faster_whisper",
    "سبيتش_ريكوجنيزير_ريكوجنيز_فوسك": "speech_recognition.Recognizer.recognize_vosk",
    "سبيتش_ريكوجنيزير_ريكوجنيز_كوهير_ابي": "speech_recognition.Recognizer.recognize_cohere_api",
    "سبيتش_ريكوجنيزير_ريكوجنيز_ليكس": "speech_recognition.Recognizer.recognize_lex",
    "سبيتش_ريكوجنيزير_ريكوجنيز_نيمو": "speech_recognition.Recognizer.recognize_nemo",
    "سبيتش_ريكوجنيزير_ريكوجنيز_هاونديفي": "speech_recognition.Recognizer.recognize_houndify",
    "سبيتش_ريكوجنيزير_ريكوجنيز_وبيني": "speech_recognition.Recognizer.recognize_openai",
    "سبيتش_ريكوجنيزير_ريكوجنيز_وهيسبير": "speech_recognition.Recognizer.recognize_whisper",
    "سبيتش_ريكوجنيزير_ريكوجنيز_ويت": "speech_recognition.Recognizer.recognize_wit",
    "سبيتش_ريكوجنيزير_ريكوجنيز_يبم": "speech_recognition.Recognizer.recognize_ibm",
    "سبيتش_ريكوجنيزير_ريكورد": "speech_recognition.Recognizer.record",
    "سبيتش_ريكوجنيزير_سنوبوي_انتظار_فور_هوت_كلمة": "speech_recognition.Recognizer.snowboy_wait_for_hot_word",
    "سبيتش_ريكوجنيزير_ليستين": "speech_recognition.Recognizer.listen",
    "سبيتش_ريكوجنيزير_ليستين_ين_باكجراوند": "speech_recognition.Recognizer.listen_in_background",
    "سبيتش_ريكوجنيزيرس_بوكيتسفينكس_ريكوجنيز": "speech_recognition.recognizers.pocketsphinx.recognize",
    "سبيتش_ريكوجنيزيرس_جوجل_إنشاء_ريكويست_بويلدير": "speech_recognition.recognizers.google.create_request_builder",
    "سبيتش_ريكوجنيزيرس_جوجل_التيرناتيف": "speech_recognition.recognizers.google.Alternative",
    "سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير": "speech_recognition.recognizers.google.OutputParser",
    "سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير_بارس": "speech_recognition.recognizers.google.OutputParser.parse",
    "سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير_جد_بيست_هيبوثيسيس": "speech_recognition.recognizers.google.OutputParser.find_best_hypothesis",
    "سبيتش_ريكوجنيزيرس_جوجل_اوتبوت_بارسير_كونفيرت_إلى_نتيجة": "speech_recognition.recognizers.google.OutputParser.convert_to_result",
    "سبيتش_ريكوجنيزيرس_جوجل_جوجل_ريسبونس": "speech_recognition.recognizers.google.GoogleResponse",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكوجنيز_ليجاسي": "speech_recognition.recognizers.google.recognize_legacy",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير": "speech_recognition.recognizers.google.RequestBuilder",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_إلى_كونفيرت_معدل": "speech_recognition.recognizers.google.RequestBuilder.to_convert_rate",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد": "speech_recognition.recognizers.google.RequestBuilder.build",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد_بيانات": "speech_recognition.recognizers.google.RequestBuilder.build_data",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد_هيديرس": "speech_recognition.recognizers.google.RequestBuilder.build_headers",
    "سبيتش_ريكوجنيزيرس_جوجل_ريكويست_بويلدير_بويلد_ورل": "speech_recognition.recognizers.google.RequestBuilder.build_url",
    "سبيتش_ريكوجنيزيرس_جوجل_كلاود_جوجل_كلاود_ريكوجنيزير_باراميتيرس": "speech_recognition.recognizers.google_cloud.GoogleCloudRecognizerParameters",
    "سبيتش_ريكوجنيزيرس_جوجل_كلاود_جوجل_كلاود_سبيتش_V_1_باراميتيرس": "speech_recognition.recognizers.google_cloud.GoogleCloudSpeechV1Parameters",
    "سبيتش_ريكوجنيزيرس_جوجل_كلاود_ريكوجنيز": "speech_recognition.recognizers.google_cloud.recognize",
    "سبيتش_ريكوجنيزيرس_جوجل_نتيجة": "speech_recognition.recognizers.google.Result",
    "سبيتش_ريكوجنيزيرس_جوجل_وبتين_ترانسكريبتيون": "speech_recognition.recognizers.google.obtain_transcription",
    "سبيتش_ريكوجنيزيرس_فوسك_ريكوجنيز": "speech_recognition.recognizers.vosk.recognize",
    "سبيتش_ريكوجنيزيرس_فوسك_فوسك_ريسبونس": "speech_recognition.recognizers.vosk.VoskResponse",
    "سبيتش_ريكوجنيزيرس_كوهير_ابي_ريكوجنيز": "speech_recognition.recognizers.cohere_api.recognize",
    "سبيتش_ريكوجنيزيرس_نيمو_ريكوجنيز": "speech_recognition.recognizers.nemo.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_ابي_أساس_افتح_AI_كومباتيبل_ريكوجنيزير": "speech_recognition.recognizers.whisper_api.base.OpenAICompatibleRecognizer",
    "سبيتش_ريكوجنيزيرس_وهيسبير_ابي_أساس_افتح_AI_كومباتيبل_ريكوجنيزير_ريكوجنيز": "speech_recognition.recognizers.whisper_api.base.OpenAICompatibleRecognizer.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_ابي_جروق_جروق_وبتيونال_باراميتيرس": "speech_recognition.recognizers.whisper_api.groq.GroqOptionalParameters",
    "سبيتش_ريكوجنيزيرس_وهيسبير_ابي_جروق_ريكوجنيز": "speech_recognition.recognizers.whisper_api.groq.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_ابي_وبيني_افتح_AI_وبتيونال_باراميتيرس": "speech_recognition.recognizers.whisper_api.openai.OpenAIOptionalParameters",
    "سبيتش_ريكوجنيزيرس_وهيسبير_ابي_وبيني_ريكوجنيز": "speech_recognition.recognizers.whisper_api.openai.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_ترانسكريب_اوتبوت_أساس": "speech_recognition.recognizers.whisper_local.base.TranscribeOutputBase",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_ترانسكريبابل": "speech_recognition.recognizers.whisper_local.base.Transcribable",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_ترانسكريبابل_ترانسكريب": "speech_recognition.recognizers.whisper_local.base.Transcribable.transcribe",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_وهيسبير_كومباتيبل_ريكوجنيزير": "speech_recognition.recognizers.whisper_local.base.WhisperCompatibleRecognizer",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_وهيسبير_كومباتيبل_ريكوجنيزير_ريكوجنيز": "speech_recognition.recognizers.whisper_local.base.WhisperCompatibleRecognizer.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ترانسكريب_وبتيونال_باراميتيرس": "speech_recognition.recognizers.whisper_local.faster_whisper.TranscribeOptionalParameters",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ترانسكريبابل_ادابتير": "speech_recognition.recognizers.whisper_local.faster_whisper.TranscribableAdapter",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ترانسكريبابل_ادابتير_ترانسكريب": "speech_recognition.recognizers.whisper_local.faster_whisper.TranscribableAdapter.transcribe",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ريكوجنيز": "speech_recognition.recognizers.whisper_local.faster_whisper.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_ينيت_وبتيونال_باراميتيرس": "speech_recognition.recognizers.whisper_local.faster_whisper.InitOptionalParameters",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ترانسكريب_وبتيونال_باراميتيرس": "speech_recognition.recognizers.whisper_local.whisper.TranscribeOptionalParameters",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ترانسكريبابل_ادابتير": "speech_recognition.recognizers.whisper_local.whisper.TranscribableAdapter",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ترانسكريبابل_ادابتير_ترانسكريب": "speech_recognition.recognizers.whisper_local.whisper.TranscribableAdapter.transcribe",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_حمّل_موديل_وبتيونال_باراميتيرس": "speech_recognition.recognizers.whisper_local.whisper.LoadModelOptionalParameters",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_ريكوجنيز": "speech_recognition.recognizers.whisper_local.whisper.recognize",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_سيجمينت": "speech_recognition.recognizers.whisper_local.whisper.Segment",
    "سبيتش_كلي_دونلود_فوسك_موديل": "speech_recognition.cli.download_vosk_model",
    "سبيتش_كلي_مين": "speech_recognition.cli.main",
    "سبيتش_ميكروفون": "speech_recognition.Microphone",
    "سبيتش_ميكروفون_جلب_بياوديو": "speech_recognition.Microphone.get_pyaudio",
    "سبيتش_ميكروفون_قائمة_ميكروفون_ناميس": "speech_recognition.Microphone.list_microphone_names",
    "سبيتش_ميكروفون_قائمة_وركينج_ميكروفونيس": "speech_recognition.Microphone.list_working_microphones",
    "سبيتش_يكسيبتيونس_انتظار_مهلة_خطأ": "speech_recognition.exceptions.WaitTimeoutError",
    "سبيتش_يكسيبتيونس_ترانسكريبتيون_فيليد": "speech_recognition.exceptions.TranscriptionFailed",
    "سبيتش_يكسيبتيونس_ترانسكريبتيون_نوت_ريدي": "speech_recognition.exceptions.TranscriptionNotReady",
    "سبيتش_يكسيبتيونس_ريكويست_خطأ": "speech_recognition.exceptions.RequestError",
    "سبيتش_يكسيبتيونس_سيتوب_خطأ": "speech_recognition.exceptions.SetupError",
    "سبيتش_يكسيبتيونس_ونكنون_قيمة_خطأ": "speech_recognition.exceptions.UnknownValueError",
}

SPEECH_RECOGNITION_CONSTS = {
    "سبيتش_ريكوجنيزيرس_جوجل_كلاود_TYPE_تشيكينج": "speech_recognition.recognizers.google_cloud.TYPE_CHECKING",
    "سبيتش_ريكوجنيزيرس_جوجل_يندبوينت": "speech_recognition.recognizers.google.ENDPOINT",
    "سبيتش_ريكوجنيزيرس_فوسك_TYPE_تشيكينج": "speech_recognition.recognizers.vosk.TYPE_CHECKING",
    "سبيتش_ريكوجنيزيرس_نيمو_TYPE_تشيكينج": "speech_recognition.recognizers.nemo.TYPE_CHECKING",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_أساس_TYPE_تشيكينج": "speech_recognition.recognizers.whisper_local.base.TYPE_CHECKING",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_فاستير_وهيسبير_TYPE_تشيكينج": "speech_recognition.recognizers.whisper_local.faster_whisper.TYPE_CHECKING",
    "سبيتش_ريكوجنيزيرس_وهيسبير_لوكال_وهيسبير_TYPE_تشيكينج": "speech_recognition.recognizers.whisper_local.whisper.TYPE_CHECKING",
}

IMPORT_MODULES = ['speech_recognition', 'speech_recognition.audio', 'speech_recognition.cli', 'speech_recognition.exceptions', 'speech_recognition.recognizers.cohere_api', 'speech_recognition.recognizers.google', 'speech_recognition.recognizers.google_cloud', 'speech_recognition.recognizers.nemo', 'speech_recognition.recognizers.pocketsphinx', 'speech_recognition.recognizers.vosk', 'speech_recognition.recognizers.whisper_api.base', 'speech_recognition.recognizers.whisper_api.groq', 'speech_recognition.recognizers.whisper_api.openai', 'speech_recognition.recognizers.whisper_local.base', 'speech_recognition.recognizers.whisper_local.faster_whisper', 'speech_recognition.recognizers.whisper_local.whisper']
IMPORT_CHECK = r"(?<![\w.])(?:speech_recognition)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPEECH_RECOGNITION_HELP = [
    "# speech_recognition - التعرف على الكلام",
]

_SPEECH_RECOGNITION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _speech_recognition_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPEECH_RECOGNITION_CONSTS:
        return SPEECH_RECOGNITION_CONSTS[word]
    if word in SPEECH_RECOGNITION_FUNCS:
        return SPEECH_RECOGNITION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPEECH_RECOGNITION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPEECH_RECOGNITION_TOKEN.sub(_speech_recognition_replace, text)
