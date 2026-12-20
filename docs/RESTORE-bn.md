# ব্যাকআপ থেকে ওয়েবসাইট ফেরানো
1. `IELTS-Master-backup-lite-2026-12-21.zip` ফাইলটা Claude-কে দিন এবং বলুন: "এই ব্যাকআপ থেকে পুরো ওয়েবসাইট আগের মতো ফিরিয়ে দাও।"
2. জিপে সব কোড/টেস্ট/ডিজাইন আছে (www/, tools/, worker/, docs/, .github/)। অডিও ফাইল (Listening mp3) জিপে নেই — সেগুলো GitHub রিপোতে আছে (`www/audio`), না থাকলে নিজের কপি থেকে দিন।
3. কোনো secret/API key এতে নেই। Cloudflare Worker-এর key আলাদা Secrets-এ থাকে।
4. GitHub-এ সবসময় commit ইতিহাস আছে: ভুল হলে আগের commit-এ ফেরা যায় (Claude-কে বললেই করে দেবে)।
