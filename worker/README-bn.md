# Gemini প্রক্সি চালু করার ধাপ (Cloudflare, ফ্রি)

1. dash.cloudflare.com এ ফ্রি অ্যাকাউন্ট খুলুন।
2. Workers & Pages → Create → Create Worker → নাম দিন `ielts-ai` → Deploy।
3. Edit code চাপুন, সব মুছে `worker/gemini-proxy.js` এর পুরো লেখা পেস্ট করুন → Deploy।
4. Settings → Variables and Secrets → Add:
   - Type **Secret**, নাম `GEMINI_API_KEY`, মান = আপনার Gemini API key।
   - (ঐচ্ছিক) Type Text, নাম `ALLOW_ORIGIN`, মান `https://ieltsmaster.github.io`
5. Worker এর লিংকটা (https://ielts-ai.XXXX.workers.dev) আমাকে পাঠান। আমি অ্যাপে বসিয়ে দেব।

## ব্যাকআপ AI (Groq / OpenRouter / Cerebras)
Gemini-র কোটা শেষ বা সার্ভার ব্যস্ত হলে Worker নিজে থেকে নিচের ক্রমে চেষ্টা করে (শুধু লেখা, অডিও নয়)।
Cloudflare → Worker → Settings → Variables and Secrets-এ Secret হিসেবে দিন:
- `GROQ_API_KEY` (console.groq.com → API Keys, ফ্রি)
- `OPENROUTER_API_KEY` (openrouter.ai → Keys, ফ্রি মডেল)
- `CEREBRAS_API_KEY` (cloud.cerebras.ai, ফ্রি)
ঐচ্ছিক: `GROQ_MODEL`, `OPENROUTER_MODEL`, `CEREBRAS_MODEL` (মডেলের নাম বদলালে)।
তারপর worker/gemini-proxy.js-এর নতুন কোড Worker-এ Deploy করুন।

## একাধিক Gemini key (অটো অদল-বদল)
একটা key-র কোটা শেষ হলে Worker নিজে থেকে পরের key, তারপর অন্য Gemini মডেল, তারপর Groq/OpenRouter/Cerebras চেষ্টা করে। ব্যবহারকারী কোনো ফেল মেসেজ দেখে না।
Cloudflare → Worker → Settings → Variables and Secrets-এ Secret হিসেবে আরও key দিন: `GEMINI_API_KEY_2`, `GEMINI_API_KEY_3` … (সর্বোচ্চ `_8`)।
(বা একটা Secret `GEMINI_API_KEYS`-এ কমা দিয়ে সব key)। আলাদা আলাদা Google অ্যাকাউন্টের key দিলে কোটা আলাদা হয়, তাই ভালো।
কোড বদলালে `worker/gemini-proxy.js`-এর নতুন লেখা Worker-এ পেস্ট করে Deploy করতে হবে।

## লাইভ কথা + স্ট্রিম উত্তর (নতুন)
`worker/gemini-proxy.js`-এর নতুন কোডে লাইভ ভয়েসের WebSocket (`/live`) আর স্ট্রিমিং উত্তর যোগ হয়েছে। লাইভ কথা সবার জন্য চালু করতে এই নতুন কোড Worker-এ পেস্ট করে Deploy করুন। (Gemini key Worker-এই থাকে।)
