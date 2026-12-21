# Listening টেস্ট বানানোর টেমপ্লেট (বাংলা)

## আপনি কী করবেন
1. অন্য AI-কে (ChatGPT/Gemini ইত্যাদি) নিচের **AI-কে দেওয়ার প্রম্পট** + টেস্টের PDF দিন।
2. AI যে **JSON** আর **transcript .txt** দেবে, সেগুলো Claude-কে দিন (ম্যাপ/ডায়াগ্রাম থাকলে সেই ছবিও) এবং বলুন "Listening Test N যোগ করো"।
3. Claude এক কমান্ডে পেজ বানাবে (`python3 tools/build_listening_spec.py spec.json N`), চেক করবে (`tools/check_listening_test.py N` → 40/40), লক রেখে পুশ করবে। অডিও `www/audio/Test N.mp3` আপনি আপলোড করবেন।

## সাপোর্টেড প্রশ্নের ধরন (block type)
| type | কাজে লাগে |
|---|---|
| `title`, `instructions` | "Questions 1–5" শিরোনাম, নির্দেশনা |
| `notes` | Form / Notes / Sentence completion (ফাঁকা = `{{n}}`) |
| `table` | Table completion |
| `mcq` | A/B/C (একটি উত্তর) |
| `multi` | Choose TWO (উত্তর key: `"q1-q2":["A","C"]`) |
| `matching` | বক্স থেকে টেনে মেলানো (drag & drop) |
| `map` | ম্যাপ/ডায়াগ্রাম + A–I বাটন (ছবি লাগবে) |
| `letters` | ছবি ছাড়া A/B/C বাটন (যেমন কোন বাড়ির কী সুবিধা) |
| `html` | বিশেষ কিছু হলে সরাসরি HTML |
ফাইল: `tools/listening_specs/_TEMPLATE.json` (সব টাইপের উদাহরণ), `_TEMPLATE_transcript.txt`।

## AI-কে দেওয়ার প্রম্পট (কপি করুন)
```
আমি তোমাকে একটি IELTS Listening টেস্টের PDF দিচ্ছি (প্রশ্ন + Answer Key + Transcript)।
এটি থেকে ঠিক নিচের ফরম্যাটে একটি JSON দাও (শুধু JSON, ব্যাখ্যা নয়) এবং আলাদা একটি transcript টেক্সট।
নিয়ম:
- "title": "IELTS Listening <Month> 2026 Test <N>"; "parts": ঠিক ৪টি অংশ (প্রতিটি block-এর লিস্ট)।
- প্রশ্নের শব্দ, নির্দেশনা ও word-limit PDF থেকে হুবহু। ফাঁকা জায়গা {{প্রশ্ননম্বর}} দিয়ে।
- Block type: title, instructions, notes(lines: স্ট্রিং বা {"sub":".."}), table(columns,rows), mcq(q,text,options),
  multi(q1,q2,text,options), matching(id,rows[[q,label]],options), map(image,alt,letters,rows), letters(letters,rows), html।
- "answers": ১–৪০ সব উত্তর, প্রতিটি গ্রহণযোগ্য রূপের লিস্ট (যেমন ["colour","color"], তারিখ/সংখ্যা অঙ্কে ও কথায়)।
  Choose TWO হলে key হবে "12-13":["A","C"]।
- "evidence": প্রতি প্রশ্নের জন্য {"q":["transcript-এর বাক্যে মেলানোর regex","bold করার শব্দ"]}।
- transcript: "Part 1 – <title>" লাইন দিয়ে শুরু, Part 2/3/4 একই ভাবে; পেজ নম্বর/হেডার বাদ।
- PDF-এর Answer Key আর transcript না মিললে আলাদা করে জানাও।
উদাহরণ ফরম্যাট: (এখানে _TEMPLATE.json-এর কনটেন্ট পেস্ট করুন)
```

## নোট
- Listening Test 16–20 এখন **লক** (Admin → Listening টেস্ট থেকে সবার জন্য খোলা/Prime-only/লুকানো যায়)।
- অডিও আপলোডের পর হাইলাইট সময় মেলাতে Claude-কে বলুন: `tools/align_transcripts.py` চালাতে।
