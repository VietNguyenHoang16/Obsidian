---
title: "T15-02 - Devices, Connectivity & Basic Troubleshooting"
unit: "T15"
topic: "Technology, Internet & Social Media"
level: "B2 - C1"
type: "lesson"
status: "not-started"
priority: "Essential"
tags:
  - english
  - unit/t15
  - level/b2-c1
  - lesson/troubleshooting
  - topic/technology-internet
created: 2026-12-25
---

# T15-02 - Devices, Connectivity & Basic Troubleshooting

**Diagnose Wi-Fi, battery & app failures clearly · Write crisp IT support tickets**

[[T15-01 Complete Vocabulary for Technology & Everyday Tech|← Previous]] · [[T15-00 Dashboard|Map]] · [[T15-03 Apps, Cloud Storage, Subscriptions & Notifications|Next →]]

## Learning Objectives

- [ ] I can describe connectivity problems naturally (*spotty connection, keeps dropping, dead zone, hotspot, buffer, throttle*) (`Q1–4`).
- [ ] I can follow and narrate basic troubleshooting steps in order (*force quit, clear cache, reboot, reinstall, factory reset*) (`Q5–8`).
- [ ] I can report battery/hardware issues and write a concise IT ticket with useful context (`Q9–12`).

---

## 1. Troubleshooting Decision Flow

```mermaid
flowchart TD
    A["App or Wi-Fi acting up?"] --> B{"One app or everything?"}
    B -->|One app| C["Force quit & reopen"]
    C --> D{"Still glitching?"}
    D -->|Yes| E["Clear cache / reinstall"]
    B -->|Everything| F["Toggle Wi-Fi / airplane mode"]
    F --> G{"Still spotty?"}
    G -->|Yes| H["Reboot router or switch to hotspot"]
    E --> I["Log IT ticket with screenshot"]
    H --> I
```

## 2. Core Troubleshooting & Connectivity Vocabulary

| Term / Chunk | IPA (US) | Vietnamese Meaning | Natural Example |
|---|---|---|---|
| **spotty (connection)** | /ˈspɑti/ | sóng/mạng chập chờn lúc có lúc không | *Train Wi-Fi gets spotty inside tunnels.* |
| **keep dropping** | /kip ˈdrɑpɪŋ/ | cứ bị rớt mạng / ngắt kết nối liên tục | *My call keeps dropping near the kitchen.* |
| **buffer** | /ˈbʌfɚ/ | xoay vòng chờ tải video/âm thanh | *The livestream buffered for ten seconds.* |
| **force quit** | /fɔrs ˈkwɪt/ | ép tắt ứng dụng bị treo | *Force quit the frozen browser tab first.* |
| **reboot / restart** | /riˈbut/ | khởi động lại máy hoặc router | *Try rebooting the router for 30 seconds.* |
| **reinstall** | /ˌriɪnˈstɔl/ | gỡ ra cài lại ứng dụng | *Reinstalling cleared the login loop.* |
| **factory reset** | /ˈfæktəri ˈriˌsɛt/ | khôi phục cài đặt gốc (xóa sạch) | *Back up files before a factory reset.* |
| **drain (the battery)** | /dreɪn/ | làm tụt pin nhanh | *GPS navigation drains battery quickly.* |
| **overheat** | /ˌoʊvɚˈhit/ | nóng máy quá mức | *The laptop overheated on the soft bed.* |
| **dead zone** | /ˈdɛd zoʊn/ | vùng mất sóng hoàn toàn | *The basement garage is a dead zone.* |

> [!note]- Bẫy dịch Việt → Anh & Phân biệt sắc thái
> - **Không dịch *"network weak / fell"*:** tiếng Anh tự nhiên nói *the Wi-Fi is **spotty*** (chập chờn), *the connection **keeps dropping*** (cứ rớt), hoặc *the video **is buffering*** (đang xoay vòng tải). Dùng *"weak signal"* cho cột sóng điện thoại/Wi-Fi yếu thì ổn, nhưng tránh *"weak network"* lặp đi lặp lại.
> - **Phân biệt *restart / reboot* vs. *reset* vs. *factory reset*:** *restart / reboot* chỉ tắt rồi bật lại máy—**không** mất dữ liệu; *reset* thường đưa một cài đặt hoặc mật khẩu về mặc định; còn *factory reset* là **xóa sạch dữ liệu và ứng dụng** về trạng thái xuất xưởng. Đừng nói nhầm *"I reset my phone"* khi ý bạn chỉ là khởi động lại!
> - **Sắc thái *force quit* vs. *quit / close*:** *close* là đóng cửa sổ bình thường; *force quit* (Mac) hoặc *End Task* (Windows) dùng khi app đã treo cứng không phản hồi thao tác tắt thường.
> - **Cụm *battery health* vs. *battery drain*:** *drain* nói về tốc độ tụt pin trong lúc dùng (*video calls drain my battery*); *battery health* nói về mức độ chai pin dài hạn sau nhiều chu kỳ sạc.
> - **Cách viết ticket IT gọn, dễ xử lý:** luôn ghi rõ **3 ý** — (1) triệu chứng cụ thể, (2) bước đã tự thử (*reboot, clear cache*), (3) lúc lỗi bắt đầu xảy ra (*since Tuesday's update*). Thiếu bước đã thử khiến IT hỏi lại mất thời gian.

---

## 3. Sample IT Support Ticket

> **Subject:** Wi-Fi keeps dropping on Floor 3 conference room  
> Hi IT — since yesterday's router **update**, laptop Wi-Fi in Room 3B **keeps dropping** every 10 minutes during video calls. It seems isolated to that corner, almost like a **dead zone**, since switching to my phone **hotspot** stays steady. I already tried toggling Wi-Fi and **rebooting** my laptop twice, yet the calls still **buffer**. Screenshot attached — could you check that access point before Thursday's client demo?

> [!note]- Bản dịch
> **Tiêu đề:** Wi-Fi cứ bị rớt ở phòng họp tầng 3  
> Chào đội IT — từ sau đợt **cập nhật** router hôm qua, Wi-Fi laptop trong phòng 3B **cứ bị rớt** mỗi 10 phút khi họp video. Có vẻ lỗi chỉ xảy ra ở góc đó, gần giống **vùng chết sóng**, vì chuyển sang **điểm phát sóng** trên điện thoại thì kết nối vẫn ổn định. Mình đã thử tắt/bật Wi-Fi và **khởi động lại** laptop hai lần nhưng cuộc gọi vẫn **xoay vòng tải**. Mình đính kèm ảnh chụp màn hình — nhờ đội kiểm tra điểm phát đó trước buổi trình diễn khách hàng thứ Năm giúp nhé?

---

## 4. Practice & Mastery Assessment · 12 MCQs (Q1–Q12)

Choose the **one best answer (A, B, C, or D)**. Target: **10/12+**.

**1.** A train passenger says *"Sorry, my signal gets ___ once we enter the tunnels."* Pick the best word.
- A. viral
- B. encrypted
- C. upgraded
- D. spotty

> [!note]- 👆 Bấm xem đáp án
> **D.** *Spotty* accurately describes an uneven connection that cuts in and out.
> - **A** · *viral* describes content spreading widely online.
> - **B** · *encrypted* refers to scrambled security protection for data.
> - **C** · *upgraded* means moved to a higher plan or device version.

**2.** A movie pauses repeatedly with a spinning circle waiting to load. Which verb fits best?
- A. buffering
- B. overheating
- C. rebooting
- D. syncing

> [!note]- 👆 Bấm xem đáp án
> **A.** *Buffer* specifically names pausing to preload streaming audio or video.
> - **B** · *overheating* refers to excessive hardware temperature.
> - **C** · *rebooting* means restarting a device.
> - **D** · *syncing* keeps copies updated across devices.

**3.** *"The basement parking lot is a total ___—zero bars on any carrier."* Choose the natural phrase.
- A. data breach
- B. dark mode
- C. dead zone
- D. free trial

> [!note]- 👆 Bấm xem đáp án
> **C.** *Dead zone* refers to an area with no mobile or Wi-Fi reception.
> - **A** · *data breach* is a security leak of stored information.
> - **B** · *dark mode* is a low-light screen color theme.
> - **D** · *free trial* is a no-charge introductory subscription period.

**4.** Your office internet goes down, so you share mobile data from your phone to your laptop. What is that?
- A. a hotspot
- B. an update
- C. a cache
- D. a profile

> [!note]- 👆 Bấm xem đáp án
> **A.** A *hotspot* shares cellular data wirelessly so another device can connect.
> - **B** · *update* installs newer software versions.
> - **C** · *cache* holds temporary local app files.
> - **D** · *profile* is a user's visible account page.

**5.** Which action **wipes all personal files and restores the device to factory defaults**?
- A. toggling airplane mode
- B. clearing one browser tab
- C. doing a factory reset
- D. rebooting the laptop

> [!note]- 👆 Bấm xem đáp án
> **C.** A *factory reset* erases personal apps/data and returns software to out-of-the-box defaults.
> - **A** · toggling airplane mode simply disconnects and reconnects radios briefly.
> - **B** · closing a tab leaves all files untouched.
> - **D** · rebooting restarts the system without wiping saved data.

**6.** One single chat app is frozen, while every other window responds normally. What is the **smartest first step**?
- A. Force quit that app
- B. Wipe the whole laptop
- C. Buy a new router
- D. Cancel your cloud plan

> [!note]- 👆 Bấm xem đáp án
> **A.** *Force quitting* stops just the frozen app without disrupting other work or data.
> - **B** · wiping the laptop is drastic and unnecessary for one stuck app.
> - **C** · router hardware does not fix a single unresponsive local window.
> - **D** · cloud billing is unrelated to a local app freeze.

**7.** Why should you **not** say *"I reset my phone"* when you only turned it off and back on?
- A. *Reset* strictly describes charging a phone overnight.
- B. *Reset* can imply erasing data or restoring defaults.
- C. *Restart* can only be used for office desktop printers.
- D. *Reboot* means permanently uninstalling all system apps.

> [!note]- 👆 Bấm xem đáp án
> **B.** *Reset* often implies reverting settings or wiping data, whereas *restart / reboot* means a simple power cycle.
> - **A** · charging is unrelated to *reset*.
> - **C** · *restart* works for phones, laptops, tablets, and routers alike.
> - **D** · *reboot* never uninstalls apps.

**8.** *"I kept getting stuck in a login loop, so I deleted the app and ___ it."* Pick the best verb.
- A. buffered
- B. reinstalled
- C. overheated
- D. throttled

> [!note]- 👆 Bấm xem đáp án
> **B.** *Reinstall* means removing an app and installing a fresh copy to clear corrupted files.
> - **A** · *buffered* describes waiting for streaming data to load.
> - **C** · *overheated* refers to excessive heat.
> - **D** · *throttled* means a provider slowed connection speed intentionally.

**9.** *"Running maps and full brightness all afternoon really ___ my battery."* Choose the natural verb.
- A. syncs
- B. clears
- C. toggles
- D. drains

> [!note]- 👆 Bấm xem đáp án
> **D.** *Drain* is the go-to collocation for using up battery charge quickly.
> - **A** · *syncs* matches files or calendars across devices.
> - **B** · *clears* pairs with *cache/history*, not battery power.
> - **C** · *toggles* flips an on/off switch.

**10.** A friend says her laptop *"got so hot on a blanket it shut down to cool off."* Which verb describes that?
- A. upgraded
- B. muted
- C. overheated
- D. buffered

> [!note]- 👆 Bấm xem đáp án
> **C.** *Overheat* accurately names hardware reaching unsafe temperatures and throttling or shutting down.
> - **A** · *upgraded* means moving to better hardware/plan.
> - **B** · *muted* turns off audio or alerts.
> - **D** · *buffered* applies to streaming pauses.

**11.** Read the **IT ticket** (Section 3): what clue proves the problem is **not** a full building outage?
- A. No screenshot was attached to the message.
- B. Phone hotspot stays steady in that room.
- C. Both routers stayed unplugged all morning.
- D. The ticket skips listing any symptom dates.

> [!note]- 👆 Bấm xem đáp án
> **B.** She notes *"it seems isolated to that corner... switching to my phone hotspot stays steady."*
> - **A** · she explicitly writes *"Screenshot attached."*
> - **C** · unplugging routers is not stated.
> - **D** · she clearly cites *"since yesterday's router update."*

**12.** Which IT ticket line is **most actionable** for support staff?
- A. Something feels slow somewhere in the office lately.
- B. Everything is broken badly today, please fix fast.
- C. My computer hates the internet every single week.
- D. Wi-Fi drops after updating; rebooting failed.

> [!note]- 👆 Bấm xem đáp án
> **D.** Gives the symptom (*failed twice*), trigger (*after updating*), and step already tried (*rebooting*).
> - **A** · lacks exact app, timing, or location clues.
> - **B** · vague emotion with no troubleshooting details.
> - **C** · informal exaggeration without reproducible facts.

---

## Key Takeaways

- Describe connections cleanly: **spotty · keeps dropping · buffering · dead zone · hotspot**.
- Never mix **reboot/restart** *(safe power cycle)* with **factory reset** *(erases everything)*.

> **Next step:** Run [[After-Lesson-Practice-V2|Prompt 1]] right after this lesson, then continue to [[T15-03 Apps, Cloud Storage, Subscriptions & Notifications|T15-03 →]].
