// Noi Vu Duc Apps: song ngữ EN/VI và danh sách app. Không cookie, không theo dõi.
// Thêm app mới: thêm một mục vào APPS bên dưới (và một trang chi tiết nếu cần).

const PORTAL = "https://polar.sh/applock/portal";

const APPS = [
  {
    id: "applock", name: "AppLock", icon: "/assets/applock.png", href: "/applock/",
    platform: "mac", source: "direct", price: "$2",
    sub: { en: "Time-locked app blocker", vi: "Khóa app theo giờ" },
  },
  // Ví dụ app trên App Store:
  // { id: "x", name: "X", icon: "/assets/x.png", href: "https://apps.apple.com/app/id000",
  //   platform: "ios", source: "store", price: "Free", sub: { en: "…", vi: "…" } },
];

const STR = {
  en: {
    browse: "Browse", discover: "Discover", mac: "Mac apps", ios: "iPhone & iPad", direct: "Direct download",
    help: "Help", support: "Support", manage: "Manage purchase", language: "Language",
    privacy: "Privacy", tagShort: "AppLock",
    // Trang chủ
    eyebrow: "New on Mac", ftTitle: "Lock apps. No early exits.",
    ftBody: "Lock games, social apps or a whole browser for an hour or a week. Once it starts, nothing on your Mac can end it early.",
    alSub: "Time-locked app blocker", allApps: "All apps", none: "Nothing here yet.", appsN: (n) => n + (n === 1 ? " app" : " apps"),
    store: "App Store", directSrc: "Direct download", free: "Free",
    whyTitle: "Installing outside the App Store",
    w1h: "Checked by Apple", w1p: "Every release is signed with Developer ID and notarized by Apple. macOS opens it without warnings.",
    w2h: "Paid through Polar", w2p: "Polar handles cards and tax. Pay once, get a license key by email, use it on up to 3 Macs.",
    w3h: "Updates itself", w3p: "The app tells you when a new version is out and installs it in one step.",
    // Trang AppLock
    tag: "Time-locked app blocker for Mac", buy: "Buy — $2", download: "Download for Mac",
    note: "Free to download. A license key is needed to start locks.", bought: "Already bought?",
    sPrice: "Price", sPriceN: "one-time", sReq: "Requires", sReqN: "or later", sSize: "Size", sLang: "Languages",
    sLangN: "English, Vietnamese", sLic: "License", sLicN: "Macs per key", sizeV: "3.5 MB",
    about: "About this app",
    about1: "AppLock closes the apps you lock and keeps them closed until the time you set. There is no password to type and no button to end it early.",
    howH: "How it works",
    st1h: "Pick apps", st1p: "One app, a few apps, or a saved group such as Games, Social or Browsers.",
    st2h: "Set a time", st2p: "Anywhere from 1 minute to 30 days.",
    st3h: "Confirm", st3p: "The lock starts at once. Want a buffer? Turn on a 5-minute wait in Settings and cancel during it if you change your mind.",
    hardH: "Hard to undo, on purpose",
    h1: "Quitting AppLock or restarting your Mac doesn’t end a lock.",
    h2: "Changing the system clock doesn’t shorten it.",
    h3: "Edits to a schedule take effect 24 hours later. New schedules start right away.",
    h4: "You can only uninstall once no locks or schedules are left.",
    h5: "Every attempt to open a locked app is logged.",
    dailyH: "Day to day",
    d1: "Weekly schedules, for example social apps locked weekdays 9:00–17:00.",
    d2: "Several groups locked at once, each with its own end time.",
    d3: "A countdown in the menu bar, and a quick lock from there.",
    d4: "Open a locked app and AppLock closes it and tells you when it unlocks.",
    limitH: "What it doesn’t do",
    limitP: "It can’t block websites when a browser uses its own secure DNS or a VPN is on. It doesn’t see which pages you visit, so Stats count apps only.",
    whatsNew: "What’s new", ver: "Version 1.2.1 · Dec 30, 2026", first: "Daily limits: give a group a set time per day, and its apps stay closed until 0:00 once it’s used up. Also new: open at login, lock links, export and import groups, and Add by type. Background launches no longer pop up the locked window.",
    privH: "Privacy", noData: "Data not collected",
    noDataP: "No accounts, no analytics. The only thing AppLock sends is your license key, to check it with Polar.",
    adminH: "Why it asks for your password",
    adminP: "On first launch AppLock installs a small system service. It keeps locks running after you quit the app.",
    info: "Information", iDev: "Developer", iCat: "Category", iCatV: "Productivity", iCompat: "Compatibility",
    iCompatV: "macOS 14.0 or later", iPriceV: "$2, one-time purchase", iPay: "Payment", iSec: "Security",
    iSecV: "Developer ID, notarized by Apple", iUpd: "Updates", iUpdV: "Automatic, in the app",
    allReleases: "All releases",
    // Hỗ trợ
    supLead: "Answers to common questions about buying, licenses and AppLock. No account needed: everything is tied to the email you used at checkout.",
    manageP: "See receipts, find your license key and free up a Mac. Sign in with your purchase email; Polar sends a one-time code.",
    openPurchases: "Open my purchases", contact: "Contact",
    contactP: "Didn’t find an answer? Email us from your purchase email and tell us what you need.",
    faq: "Common questions",
    q1: "I lost my license key", a1: "Open Manage purchase and sign in with the email you used at checkout. Your key is listed there. It was also in the email Polar sent after you bought.",
    q2: "I got a new Mac", a2: "One key works on 3 Macs. To free a spot, open AppLock › Settings › License › Deactivate on the old Mac. If the old Mac is gone, remove it in Manage purchase.",
    q3: "Can I end a lock early?", a3: "No. That is the point of AppLock: once a lock starts it runs until time is up, even after a restart. If you turned on the 5-minute wait in Settings, you can cancel during that wait.",
    q4: "How do I uninstall AppLock?", a4: "Open AppLock › Settings › Uninstall. It becomes available once no locks or schedules remain, and asks for your Mac password to remove the system service.",
    q5: "Can I get a refund?", a5: "Email us from your purchase email with your order and we’ll sort it out.",
    q6: "Where is my invoice?", a6: "Receipts and invoices are in Manage purchase. Polar is the seller of record and handles tax.",
    // Quyền riêng tư
    pTitle: "Privacy", pLead: "Short version: we don’t track you, on this site or in our apps.",
    pSiteH: "This website", pSite: "No cookies, no analytics, no ads. Your language choice is saved in your browser only. Fonts load from Google Fonts.",
    pBuyH: "Buying", pBuy: "Checkout runs on Polar, the seller of record. Polar receives your email and payment details; we see your email and order so we can help you.",
    pAppH: "AppLock", pApp: "AppLock has no account and no analytics. To activate and check your license it sends your license key and your Mac model (for example “Mac15,5”) to Polar. To look for updates it downloads a file from GitHub. Your locks, groups and schedules stay on your Mac.",
    pMailH: "Email", pMail: "If you email support, we use your message only to answer you.",
    pUpdated: "Last updated: Dec 21, 2026",
    terms: "Terms",
    tTitle: "Terms of Use", tLead: "These terms cover AppLock for Mac, sold on this site by Noi Vu Duc. By using AppLock you agree to them. AppLock asks you to agree when you first open it, and again if these terms change.",
    tUseH: "What AppLock does", tUse: "AppLock closes the apps and blocks the websites you choose, for a time you set: a one-off lock, a weekly schedule or a daily limit. It is a tool to help you focus. It is not parental control and not a security product.",
    tLockH: "Locks can't be ended early", tLock: "Once a lock starts it runs until its time is up, even if you quit AppLock or restart the Mac. You can extend a lock but not shorten it. If you turn on the 5-minute wait in Settings, you can cancel a lock only during that wait. Changing a schedule, or loosening or deleting a daily limit, takes effect after 24 hours. You can uninstall AppLock only when no lock, schedule or limit is active. We cannot unlock a Mac for you, and we will not help you get around a lock.",
    tRiskH: "Your choices, your responsibility", tRisk: "A locked app is closed each time it opens. Apps open when a lock starts get 30 seconds to save, then they close, and unsaved work can be lost. Don't lock apps you may need in an emergency, for work you can't miss, or for your health and safety, such as Messages, Mail, FaceTime, Zoom or Slack. You decide what to lock and for how long. We are not responsible for messages, calls, deadlines or data you miss or lose because of a lock you set.",
    tSvcH: "The background service", tSvc: "To enforce locks, AppLock installs a service that runs with administrator rights. It closes locked apps and blocks websites by editing a marked section of /etc/hosts. Core parts of macOS, such as Finder, Dock and System Settings, can't be locked. Website blocking doesn't work when a browser uses its own secure DNS or when a VPN is on.",
    tLicH: "License", tLic: "You can download AppLock and look around for free. Locking needs a license key, a one-time $2 purchase. One key works on up to 3 Macs; you can free a spot in AppLock › Settings › License or in Manage purchase. Don't share, sell or publish your key. AppLock checks your key with Polar, and we may deactivate keys that are shared publicly or bought with fraudulent payments.",
    tPayH: "Payment and refunds", tPay: "Polar is the seller of record. Polar takes payment, handles tax and sends your receipt; Polar's own terms also apply to your purchase. If AppLock doesn't work for you, email us from your purchase email with your order and we'll look at each request. Refunds are issued through Polar, and Polar may also refund a payment under its own terms.",
    tUpdH: "Updates", tUpd: "AppLock checks for updates from GitHub and installs them only when you agree. We may change or remove features in later versions.",
    tWarrH: "No warranty", tWarr: "AppLock is provided as is, without warranties of any kind. As far as the law allows, we are not liable for indirect or consequential loss, and our total liability is limited to the amount you paid for AppLock. Some places don't allow these limits, so they may not apply to you; nothing here takes away rights you have under consumer law.",
    tChgH: "Changes", tChg: "We may update these terms. If a change matters for how you use AppLock, the app asks you to agree again. Questions go to the email below.",
    tUpdated: "Last updated: Dec 30, 2026",
    nfTitle: "Page not found", nfBody: "The page you’re looking for isn’t here.", nfBack: "Back to all apps", guide: "How to block apps on Mac",
  },
  vi: {
    browse: "Duyệt", discover: "Khám phá", mac: "App cho Mac", ios: "iPhone & iPad", direct: "Tải trực tiếp",
    help: "Trợ giúp", support: "Hỗ trợ", manage: "Quản lý giao dịch", language: "Ngôn ngữ",
    privacy: "Quyền riêng tư", tagShort: "AppLock",
    eyebrow: "Mới trên Mac", ftTitle: "Khóa app. Không mở sớm được.",
    ftBody: "Khóa game, mạng xã hội hay cả trình duyệt trong một giờ hoặc một tuần. Đã bắt đầu thì không gì trên máy kết thúc sớm được.",
    alSub: "Khóa app theo giờ", allApps: "Tất cả ứng dụng", none: "Chưa có app nào ở đây.", appsN: (n) => n + " app",
    store: "App Store", directSrc: "Tải trực tiếp", free: "Miễn phí",
    whyTitle: "Cài app ngoài App Store",
    w1h: "Apple đã kiểm tra", w1p: "Mỗi bản phát hành được ký Developer ID và Apple notarize. macOS mở bình thường, không cảnh báo.",
    w2h: "Thanh toán qua Polar", w2p: "Polar xử lý thẻ và thuế. Mua một lần, nhận mã kích hoạt qua email, dùng trên tối đa 3 máy Mac.",
    w3h: "Tự cập nhật", w3p: "App tự báo khi có bản mới và cài trong một bước.",
    tag: "Khóa app theo giờ trên Mac", buy: "Mua — $2", download: "Tải về cho Mac",
    note: "Tải về miễn phí. Cần mã kích hoạt để bắt đầu khóa.", bought: "Đã mua?",
    sPrice: "Giá", sPriceN: "mua một lần", sReq: "Yêu cầu", sReqN: "trở lên", sSize: "Dung lượng", sLang: "Ngôn ngữ",
    sLangN: "Tiếng Anh, tiếng Việt", sLic: "Giấy phép", sLicN: "máy Mac mỗi mã", sizeV: "3,5 MB",
    about: "Giới thiệu",
    about1: "AppLock đóng các app bạn đã khóa và giữ chúng đóng đến đúng giờ bạn đặt. Không có mật khẩu để nhập, cũng không có nút kết thúc sớm.",
    howH: "Cách dùng",
    st1h: "Chọn app", st1p: "Một app, vài app, hoặc một nhóm đã lưu như Trò chơi, Mạng xã hội, Trình duyệt.",
    st2h: "Đặt thời gian", st2p: "Từ 1 phút đến 30 ngày.",
    st3h: "Xác nhận", st3p: "Khóa bắt đầu ngay. Muốn có khoảng đệm? Bật 5 phút chờ trong Cài đặt, trong lúc chờ vẫn hủy được.",
    hardH: "Cố tình khó gỡ",
    h1: "Thoát AppLock hay khởi động lại máy không kết thúc khóa.",
    h2: "Đổi giờ hệ thống không rút ngắn khóa.",
    h3: "Sửa lịch khóa phải 24 giờ sau mới có hiệu lực. Lịch mới thì chạy ngay.",
    h4: "Chỉ gỡ cài đặt được khi không còn khóa hay lịch nào.",
    h5: "Mỗi lần mở app đang khóa đều được ghi lại.",
    dailyH: "Dùng hằng ngày",
    d1: "Lịch hằng tuần, ví dụ khóa mạng xã hội 9:00–17:00 các ngày trong tuần.",
    d2: "Khóa nhiều nhóm cùng lúc, mỗi nhóm hết giờ riêng.",
    d3: "Đếm ngược trên thanh menu, khóa nhanh ngay từ đó.",
    d4: "Mở app đang khóa thì AppLock đóng nó lại và báo giờ mở.",
    limitH: "Điều AppLock không làm",
    limitP: "Không chặn được website khi trình duyệt bật DNS bảo mật riêng hoặc khi dùng VPN. Không biết bạn mở trang nào, nên Thống kê chỉ đếm app.",
    whatsNew: "Có gì mới", ver: "Phiên bản 1.2.1 · 30/12/2026", first: "Giới hạn mỗi ngày: đặt thời gian được dùng cho một nhóm, hết giờ thì app bị đóng tới 0:00. Thêm: mở khi đăng nhập, link để khóa, xuất và nhập nhóm, Thêm theo loại. App bị chạy ngầm không còn bật cửa sổ đang khóa.",
    privH: "Quyền riêng tư", noData: "Không thu thập dữ liệu",
    noDataP: "Không tài khoản, không theo dõi. Thứ duy nhất AppLock gửi đi là mã kích hoạt, để Polar kiểm tra.",
    adminH: "Vì sao cần mật khẩu",
    adminP: "Lần đầu mở, AppLock cài một dịch vụ hệ thống nhỏ. Dịch vụ này giữ khóa chạy cả khi bạn thoát app.",
    info: "Thông tin", iDev: "Nhà phát triển", iCat: "Thể loại", iCatV: "Năng suất", iCompat: "Tương thích",
    iCompatV: "macOS 14.0 trở lên", iPriceV: "$2, mua một lần", iPay: "Thanh toán", iSec: "Bảo mật",
    iSecV: "Developer ID, Apple notarize", iUpd: "Cập nhật", iUpdV: "Tự động trong app",
    allReleases: "Tất cả phiên bản",
    supLead: "Câu trả lời cho các câu hỏi hay gặp về mua hàng, mã kích hoạt và AppLock. Không cần tài khoản: mọi thứ gắn với email bạn dùng khi thanh toán.",
    manageP: "Xem hóa đơn, tìm mã kích hoạt và gỡ máy cũ. Đăng nhập bằng email đã mua hàng; Polar sẽ gửi mã xác nhận một lần.",
    openPurchases: "Mở giao dịch của tôi", contact: "Liên hệ",
    contactP: "Chưa thấy câu trả lời? Gửi email cho chúng tôi từ email đã mua hàng, kèm điều bạn cần.",
    faq: "Câu hỏi thường gặp",
    q1: "Tôi mất mã kích hoạt", a1: "Mở Quản lý giao dịch và đăng nhập bằng email đã dùng khi thanh toán. Mã của bạn nằm ở đó. Mã cũng có trong email Polar gửi sau khi mua.",
    q2: "Tôi đổi máy Mac mới", a2: "Một mã dùng được trên 3 máy. Để trống một chỗ, mở AppLock › Cài đặt › License › Gỡ kích hoạt trên máy cũ. Nếu không còn máy cũ, gỡ nó trong Quản lý giao dịch.",
    q3: "Tôi có thể kết thúc khóa sớm không?", a3: "Không. Đó chính là mục đích của AppLock: đã khóa thì chạy đến hết giờ, kể cả khi khởi động lại máy. Nếu đã bật 5 phút chờ trong Cài đặt, bạn vẫn hủy được trong lúc chờ.",
    q4: "Gỡ AppLock thế nào?", a4: "Mở AppLock › Cài đặt › Gỡ cài đặt. Nút này dùng được khi không còn khóa hay lịch nào, và sẽ hỏi mật khẩu máy để gỡ dịch vụ hệ thống.",
    q5: "Tôi có được hoàn tiền không?", a5: "Gửi email cho chúng tôi từ email đã mua hàng, kèm thông tin đơn hàng, chúng tôi sẽ xử lý.",
    q6: "Hóa đơn ở đâu?", a6: "Biên lai và hóa đơn nằm trong Quản lý giao dịch. Polar là bên bán chính thức và lo phần thuế.",
    pTitle: "Quyền riêng tư", pLead: "Nói ngắn gọn: chúng tôi không theo dõi bạn, trên trang này hay trong app.",
    pSiteH: "Trang web này", pSite: "Không cookie, không phân tích, không quảng cáo. Lựa chọn ngôn ngữ chỉ lưu trong trình duyệt của bạn. Phông chữ tải từ Google Fonts.",
    pBuyH: "Mua hàng", pBuy: "Thanh toán chạy trên Polar, bên bán chính thức. Polar nhận email và thông tin thanh toán của bạn; chúng tôi thấy email và đơn hàng để hỗ trợ bạn.",
    pAppH: "AppLock", pApp: "AppLock không có tài khoản và không phân tích. Để kích hoạt và kiểm tra giấy phép, app gửi mã kích hoạt và đời máy Mac (ví dụ “Mac15,5”) tới Polar. Để tìm bản cập nhật, app tải một tệp từ GitHub. Khóa, nhóm và lịch của bạn chỉ nằm trên máy.",
    pMailH: "Email", pMail: "Nếu bạn gửi email hỗ trợ, chúng tôi chỉ dùng nội dung đó để trả lời bạn.",
    pUpdated: "Cập nhật lần cuối: 21/12/2026",
    terms: "Điều khoản",
    tTitle: "Điều khoản sử dụng", tLead: "Điều khoản này áp dụng cho AppLock trên Mac, bán trên trang này bởi Noi Vu Duc. Dùng AppLock là bạn đồng ý với điều khoản này. AppLock hỏi bạn đồng ý khi mở lần đầu, và hỏi lại nếu điều khoản thay đổi.",
    tUseH: "AppLock làm gì", tUse: "AppLock đóng các app và chặn các website bạn chọn, trong khoảng thời gian bạn đặt: khóa một lần, lịch hằng tuần hoặc giới hạn mỗi ngày. Đây là công cụ giúp bạn tập trung, không phải công cụ kiểm soát của phụ huynh hay sản phẩm bảo mật.",
    tLockH: "Không kết thúc khóa sớm được", tLock: "Khóa đã bắt đầu thì chạy tới hết giờ, kể cả khi bạn thoát AppLock hay khởi động lại máy. Bạn gia hạn được nhưng không rút ngắn được. Nếu bật chờ 5 phút trong Cài đặt, bạn chỉ hủy được khóa trong 5 phút chờ đó. Sửa lịch lặp, nới hay xóa giới hạn mỗi ngày có hiệu lực sau 24 giờ. Chỉ gỡ được AppLock khi không còn khóa, lịch hay giới hạn nào. Chúng tôi không mở khóa máy giúp bạn được, và sẽ không giúp bạn lách khóa.",
    tRiskH: "Bạn chọn, bạn chịu trách nhiệm", tRisk: "App đang khóa bị đóng mỗi lần mở. App đang mở lúc khóa bắt đầu có 30 giây để lưu rồi bị đóng, phần chưa lưu có thể mất. Đừng khóa app bạn có thể cần khi có việc gấp, cho công việc không được lỡ, hay cho sức khỏe và an toàn, như Tin nhắn, Mail, FaceTime, Zoom hay Slack. Bạn quyết định khóa gì và khóa bao lâu. Chúng tôi không chịu trách nhiệm về tin nhắn, cuộc gọi, hạn chót hay dữ liệu bạn lỡ hoặc mất vì khóa do bạn đặt.",
    tSvcH: "Dịch vụ chạy nền", tSvc: "Để giữ khóa, AppLock cài một dịch vụ chạy bằng quyền quản trị. Dịch vụ này đóng app đang khóa và chặn website bằng cách sửa một đoạn có đánh dấu trong /etc/hosts. Các phần lõi của macOS như Finder, Dock và Cài đặt hệ thống không khóa được. Chặn website không có tác dụng khi trình duyệt dùng DNS bảo mật riêng hoặc khi bật VPN.",
    tLicH: "Giấy phép", tLic: "Bạn được tải AppLock và xem thử miễn phí. Muốn khóa thì cần license key, mua một lần giá $2. Một key dùng được trên tối đa 3 máy Mac; bạn giải phóng chỗ trong AppLock › Cài đặt › License hoặc trong Quản lý giao dịch. Đừng chia sẻ, bán hay đăng key lên mạng. AppLock kiểm tra key với Polar, và chúng tôi có thể vô hiệu key bị chia sẻ công khai hoặc mua bằng thanh toán gian lận.",
    tPayH: "Thanh toán và hoàn tiền", tPay: "Polar là bên bán chính thức. Polar nhận thanh toán, xử lý thuế và gửi biên lai; điều khoản riêng của Polar cũng áp dụng cho giao dịch của bạn. Nếu AppLock không hợp với bạn, hãy gửi email cho chúng tôi từ email đã mua, kèm thông tin đơn hàng, chúng tôi sẽ xem từng trường hợp. Tiền hoàn được trả qua Polar, và Polar cũng có thể hoàn tiền theo điều khoản của họ.",
    tUpdH: "Cập nhật", tUpd: "AppLock kiểm tra bản cập nhật từ GitHub và chỉ cài khi bạn đồng ý. Chúng tôi có thể đổi hoặc bỏ tính năng ở các bản sau.",
    tWarrH: "Không bảo đảm", tWarr: "AppLock được cung cấp nguyên trạng, không kèm bảo đảm nào. Trong phạm vi pháp luật cho phép, chúng tôi không chịu trách nhiệm về thiệt hại gián tiếp, và tổng trách nhiệm của chúng tôi không vượt quá số tiền bạn đã trả cho AppLock. Một số nơi không cho phép các giới hạn này, nên chúng có thể không áp dụng với bạn; không điều nào ở đây lấy đi quyền bạn có theo luật bảo vệ người tiêu dùng.",
    tChgH: "Thay đổi", tChg: "Chúng tôi có thể cập nhật điều khoản này. Nếu thay đổi ảnh hưởng tới cách bạn dùng AppLock, app sẽ hỏi bạn đồng ý lại. Có câu hỏi thì gửi tới email bên dưới.",
    tUpdated: "Cập nhật lần cuối: 30/12/2026",
    nfTitle: "Không tìm thấy trang", nfBody: "Trang bạn tìm không có ở đây.", nfBack: "Về danh sách app", guide: "Cách chặn app trên Mac",
  },
};

function getLang() {
  const d = document.documentElement;
  if (d.hasAttribute("data-fixed-lang")) return d.lang;
  try { const s = localStorage.getItem("lang"); if (s === "en" || s === "vi") return s; } catch {}
  return (navigator.language || "").toLowerCase().startsWith("vi") ? "vi" : "en";
}

function applyLang(lang) {
  const t = STR[lang];
  if (!document.documentElement.hasAttribute("data-fixed-lang")) document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const v = t[el.dataset.i18n];
    if (typeof v === "string") el.textContent = v;
  });
  document.querySelectorAll("[data-i18n-label]").forEach((el) => {
    const v = t[el.dataset.i18nLabel];
    if (typeof v === "string") el.setAttribute("aria-label", v);
  });
  document.querySelectorAll("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
  document.querySelectorAll("[data-href-" + lang + "]").forEach((a) => { a.href = a.getAttribute("data-href-" + lang); });
  const title = document.querySelector("[data-i18n-title]");
  if (title) document.title = t[title.dataset.i18nTitle] + " · Noi Vu Duc Apps";
  renderApps(lang);
}

function renderApps(lang) {
  const list = document.getElementById("app-list");
  if (!list) return;
  const t = STR[lang];
  const view = new URLSearchParams(location.search).get("p") || "all";
  const keep = { all: () => true, mac: (a) => a.platform === "mac", ios: (a) => a.platform === "ios", direct: (a) => a.source === "direct" }[view] || (() => true);
  const apps = APPS.filter(keep);
  list.replaceChildren(...apps.map((a) => {
    const row = document.createElement("a");
    row.className = "row"; row.href = a.href;
    const img = document.createElement("img"); img.src = a.icon; img.alt = ""; img.width = 64; img.height = 64;
    const txt = document.createElement("span"); txt.className = "txt";
    const nm = document.createElement("span"); nm.className = "nm"; nm.textContent = a.name;
    const sub = document.createElement("span"); sub.className = "sub"; sub.textContent = a.sub[lang];
    const meta = document.createElement("span"); meta.className = "meta";
    meta.textContent = (a.platform === "mac" ? "macOS" : "iOS") + " · " + (a.source === "store" ? t.store : t.directSrc);
    txt.append(nm, sub, meta);
    const pill = document.createElement("span"); pill.className = "pill"; pill.textContent = a.price === "Free" ? t.free : a.price;
    row.append(img, txt, pill);
    return row;
  }));
  const count = document.getElementById("app-count");
  if (count) count.textContent = t.appsN(apps.length);
  const empty = document.getElementById("app-empty");
  if (empty) empty.hidden = apps.length > 0;
  const heading = document.getElementById("view-title");
  if (heading) heading.textContent = { all: t.discover, mac: t.mac, ios: t.ios, direct: t.direct }[view] || t.discover;
  const feat = document.getElementById("featured");
  if (feat) feat.hidden = !(view === "all" || view === "mac" || view === "direct");
  document.querySelectorAll("[data-view]").forEach((a) => {
    if (a.dataset.view === view) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
  });
}

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-lang]").forEach((b) => b.addEventListener("click", () => {
    try { localStorage.setItem("lang", b.dataset.lang); } catch {}
    // Trang chỉ có một ngôn ngữ (bài hướng dẫn): chuyển sang bản dịch nếu có.
    const alt = document.querySelector(`link[rel="alternate"][hreflang="${b.dataset.lang}"]`);
    const to = alt && new URL(alt.href).pathname;
    if (to && to !== location.pathname) { location.pathname = to; return; }
    applyLang(b.dataset.lang);
  }));
  document.querySelectorAll("[data-portal]").forEach((a) => { a.href = PORTAL; });
  applyLang(getLang());
});
