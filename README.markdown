# Virtual Piano – Professional Edition

## English

### Overview
**Virtual Piano – Professional Edition** is a beautifully crafted, interactive desktop piano application built with **Python** and **PyQt6**. Featuring realistic key animations, high-quality sound playback, octave switching, volume control, multilingual support, and dynamic theming, it delivers a premium musical experience for beginners and enthusiasts alike.

### Key Features
- **Realistic Piano Keys**: Full octave with **white** and **black** keys (C to B, including sharps/flats).
- **High-Quality Sound**: Plays `.wav` samples for each note with **QSoundEffect**.
- **Press Animations**: Keys visually depress with **bounce effect** using `QPropertyAnimation`.
- **Octave Navigation**: Switch between octaves 1–7 using arrow buttons.
- **Volume Control**: Smooth **QSlider** with real-time volume adjustment (0–100%).
- **Multilingual UI**: Full support for **English**, **فارسی (RTL)**, **中文**, and **Русский**.
- **5 Elegant Themes**:
  - Windows Default
  - Light
  - Dark
  - Blue
  - Red
- **RTL Layout Support**: Automatic right-to-left for Persian.
- **Record Button**: Toggle recording state (ready for future MIDI export).
- **Modern Design**: Gradient keys, drop shadows, rounded corners, and professional typography.

### Requirements
- Python 3.8+
- PyQt6
- `.wav` sound files (one per note: `C4.wav`, `C#4.wav`, etc.)

### Installation
1. Ensure Python is installed.
2. Install dependency:
   ```bash
   pip install PyQt6
   ```
3. Place `.wav` files in a `sounds/` folder:
   ```
   sounds/
     C4.wav, C#4.wav, D4.wav, ..., B4.wav
     (Repeat for other octaves if needed)
   ```
4. Run the app:
   ```bash
   python piano.py
   ```

### Usage
- **Play Notes**: Click or press keys to play sounds.
- **Change Octave**: Use **left arrow** / **right arrow** buttons.
- **Adjust Volume**: Drag the slider in the header.
- **Switch Language/Theme**: Use dropdown menus.
- **Record**: Click **Record** to toggle (future: save performance).

### Screenshots
- Elegant header with volume, language & theme controls  
- Realistic piano with animated key press  
- Persian RTL interface with full translation  
- Dark theme with glowing blue pressed keys  
- Black keys with precise positioning and shadows  
- Volume slider with smooth handle  

### Technical Highlights
- **Custom QPushButton**: `PianoKey` with sound, animation, and hover effects.
- **QPropertyAnimation**: Smooth key press with bounce easing.
- **QSoundEffect**: Low-latency, simultaneous note playback.
- **Dynamic Octave System**: Rebuilds keys on octave change.
- **Cross-Platform Audio**: Works on Windows, macOS, and Linux.
- **Signal-Driven Architecture**: Clean separation of UI and logic.

### Contributing
Fork and enhance: add MIDI recording, keyboard input, sheet music display, or pedal support. Pull requests welcome!

### License
MIT License – Free for personal, educational, and commercial use.

---

## فارسی

### بررسی اجمالی
**پیانو مجازی – نسخه حرفه‌ای** یک برنامه دسکتاپ تعاملی و زیبا برای نواختن پیانو است که با **پایتون** و **PyQt6** ساخته شده. با کلیدهای واقعی، پخش صدای باکیفیت، انیمیشن‌های فشار کلید، تغییر اکتاو، کنترل حجم صدا، پشتیبانی چندزبانه و تم‌های پویا، تجربه‌ای ممتاز برای نوآموزان و علاقه‌مندان به موسیقی ارائه می‌دهد.

### ویژگی‌های کلیدی
- **کلیدهای واقعی پیانو**: یک اکتاو کامل شامل کلیدهای **سفید** و **سیاه** (دو تا سی، شامل دیز/بمل).
- **صدای باکیفیت**: پخش نمونه‌های `.wav` برای هر نت با **QSoundEffect**.
- **انیمیشن فشار کلید**: کلیدها با **افکت جهش** به صورت بصری فرو می‌روند.
- **تغییر اکتاو**: جابه‌جایی بین اکتاوهای ۱ تا ۷ با دکمه‌های جهت‌دار.
- **کنترل حجم صدا**: **لغزنده QSlider** با تنظیم لحظه‌ای (۰–۱۰۰٪).
- **رابط چندزبانه**: پشتیبانی کامل از **انگلیسی**، **فارسی (راست‌چین)**، **چینی** و **روسی**.
- **۵ تم زیبا**:
  - پیش‌فرض ویندوز
  - روشن
  - تاریک
  - آبی
  - قرمز
- **پشتیبانی راست‌چین**: جهت‌گیری خودکار برای فارسی.
- **دکمه ضبط**: فعال/غیرفعال کردن حالت ضبط (آماده برای خروجی MIDI).
- **طراحی مدرن**: کلیدهای گرادیانتی، سایه، گوشه‌های گرد و تایپوگرافی حرفه‌ای.

### پیش‌نیازها
- پایتون ۳.۸ یا بالاتر
- PyQt6
- فایل‌های صوتی `.wav` (یکی برای هر نت: `C4.wav`, `C#4.wav` و غیره)

### نصب
۱. پایتون را نصب کنید.
۲. وابستگی را نصب کنید:
   ```bash
   pip install PyQt6
   ```
۳. فایل‌های `.wav` را در پوشه `sounds/` قرار دهید:
   ```
   sounds/
     C4.wav, C#4.wav, D4.wav, ..., B4.wav
     (برای اکتاوهای دیگر در صورت نیاز تکرار کنید)
   ```
۴. برنامه را اجرا کنید:
   ```bash
   python piano.py
   ```

### نحوه استفاده
- **نواختن نت‌ها**: روی کلیدها کلیک کنید یا فشار دهید.
- **تغییر اکتاو**: از دکمه‌های **چپ** / **راست** استفاده کنید.
- **تنظیم صدا**: لغزنده را در هدر بکشید.
- **تغییر زبان/تم**: از منوهای کشویی استفاده کنید.
- **ضبط**: روی **ضبط** کلیک کنید (آینده: ذخیره اجرا).

### تصاویر
- هدر زیبا با کنترل حجم، زبان و تم  
- پیانو واقعی با انیمیشن فشار کلید  
- رابط فارسی راست‌چین با ترجمه کامل  
- تم تاریک با کلیدهای آبی درخشان  
- کلیدهای سیاه با موقعیت‌یابی دقیق و سایه  
- لغزنده حجم با دستگیره نرم  

### نکات فنی
- **QPushButton سفارشی**: `PianoKey` با صدا، انیمیشن و افکت هاور.
- **QPropertyAnimation**: فشار کلید نرم با افکت جهش.
- **QSoundEffect**: پخش نت با تأخیر کم و همزمان.
- **سیستم اکتاو پویا**: بازسازی کلیدها هنگام تغییر اکتاو.
- **صدا چندپلتفرمی**: اجرا روی ویندوز، مک و لینوکس.
- **معماری مبتنی بر سیگنال**: جداسازی تمیز رابط و منطق.

### مشارکت
فورک کنید و بهبود دهید: ضبط MIDI، ورودی کیبورد، نمایش نت، یا پشتیبانی پدال. Pull requestها خوش‌آمد!

### مجوز
مجوز MIT – آزاد برای استفاده شخصی، آموزشی و تجاری.

---

## 中文

### 概述
**虚拟钢琴 – 专业版** 是一款精美互动的桌面钢琴应用，使用 **Python** 和 **PyQt6** 构建。拥有逼真的按键动画、高品质音效播放、八度切换、音量控制、多语言支持和动态主题，为初学者和音乐爱好者提供高端音乐体验。

### 主要功能
- **真实钢琴键**：完整八度包含**白键**和**黑键**（C 到 B，包括升/降调）。
- **高品质音效**：使用 **QSoundEffect** 播放每个音符的 `.wav` 样本。
- **按键动画**：按键带**弹跳效果**视觉下沉（`QPropertyAnimation`）。
- **八度切换**：使用箭头按钮在 1–7 八度间切换。
- **音量控制**：平滑 **QSlider** 实时调节（0–100%）。
- **多语言界面**：完全支持 **英语**、**波斯语（RTL）**、**中文** 和 **俄语**。
- **5 种优雅主题**：
  - Windows 默认
  - 明亮
  - 暗黑
  - 蓝色
  - 红色
- **RTL 布局支持**：波斯语自动右到左。
- **录音按钮**：切换录音状态（未来支持 MIDI 导出）。
- **现代设计**：渐变按键、投影、圆角和专业排版。

### 要求
- Python 3.8+
- PyQt6
- `.wav` 音效文件（每个音符一个：`C4.wav`, `C#4.wav` 等）

### 安装
1. 确保已安装 Python。
2. 安装依赖：
   ```bash
   pip install PyQt6
   ```
3. 将 `.wav` 文件放入 `sounds/` 文件夹：
   ```
   sounds/
     C4.wav, C#4.wav, D4.wav, ..., B4.wav
     （如需其他八度可重复）
   ```
4. 运行程序：
   ```bash
   python piano.py
   ```

### 使用方法
- **弹奏音符**：点击或按下琴键。
- **切换八度**：使用**左/右箭头**按钮。
- **调节音量**：拖动顶部滑块。
- **切换语言/主题**：使用下拉菜单。
- **录音**：点击 **录音** 切换（未来：保存演奏）。

### 截图
- 带音量、语言和主题控制的优雅顶部  
- 真实钢琴，带按键动画  
- 波斯语 RTL 界面，完整翻译  
- 暗黑主题，蓝色按下键发光  
- 黑键精确定位带阴影  
- 音量滑块，平滑手柄  

### 技术亮点
- **自定义 QPushButton**：`PianoKey` 带音效、动画和悬停效果。
- **QPropertyAnimation**：按键平滑下沉，弹跳缓动。
- **QSoundEffect**：低延迟、多音符同时播放。
- **动态八度系统**：八度切换时重建琴键。
- **跨平台音频**：支持 Windows、macOS 和 Linux。
- **信号驱动架构**：UI 与逻辑清晰分离。

### 贡献
Fork 并改进：添加 MIDI 录音、键盘输入、乐谱显示或踏板支持。欢迎 Pull Request！

### 许可证
MIT 许可证 – 免费用于个人、教育和商业用途。