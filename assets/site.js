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
    ftBody: "Pick apps, set a time, done. Quitting AppLock or restarting your Mac won’t end the lock early.",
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
    sLangN: "English, Vietnamese", sLic: "License", sLicN: "Macs per key", sizeV: "3.4 MB",
    about: "About this app",
    about1: "Most blockers have an off switch, and when focus slips you tap it. AppLock doesn’t have one. Once a lock starts, the apps stay blocked until time is up, even if you quit AppLock, change the clock or restart your Mac.",
    f1: "Lock one app in a few clicks", f2: "Group apps and lock several groups at once, each with its own time",
    f3: "Schedules that repeat every week", f4: "A short wait before each lock, to cancel or start now",
    f5: "Changing the system clock doesn’t shorten a lock", f6: "English and Vietnamese",
    whatsNew: "What’s new", ver: "Version 1.0.0 · Dec 21, 2026", first: "First release.",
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
    q3: "Can I end a lock early?", a3: "No. That is the point of AppLock: once a lock starts it runs until time is up, even after a restart. During the short wait before a lock you can still cancel it.",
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
    nfTitle: "Page not found", nfBody: "The page you’re looking for isn’t here.", nfBack: "Back to all apps",
  },
  vi: {
    browse: "Duyệt", discover: "Khám phá", mac: "App cho Mac", ios: "iPhone & iPad", direct: "Tải trực tiếp",
    help: "Trợ giúp", support: "Hỗ trợ", manage: "Quản lý giao dịch", language: "Ngôn ngữ",
    privacy: "Quyền riêng tư", tagShort: "AppLock",
    eyebrow: "Mới trên Mac", ftTitle: "Khóa app. Không mở sớm được.",
    ftBody: "Chọn app, đặt thời gian, xong. Thoát AppLock hay khởi động lại máy, khóa vẫn chạy đến hết giờ.",
    alSub: "Khóa app theo giờ", allApps: "Tất cả ứng dụng", none: "Chưa có app nào ở đây.", appsN: (n) => n + " app",
    store: "App Store", directSrc: "Tải trực tiếp", free: "Miễn phí",
    whyTitle: "Cài app ngoài App Store",
    w1h: "Apple đã kiểm tra", w1p: "Mỗi bản phát hành được ký Developer ID và Apple notarize. macOS mở bình thường, không cảnh báo.",
    w2h: "Thanh toán qua Polar", w2p: "Polar xử lý thẻ và thuế. Mua một lần, nhận mã kích hoạt qua email, dùng trên tối đa 3 máy Mac.",
    w3h: "Tự cập nhật", w3p: "App tự báo khi có bản mới và cài trong một bước.",
    tag: "Khóa app theo giờ trên Mac", buy: "Mua — $2", download: "Tải về cho Mac",
    note: "Tải về miễn phí. Cần mã kích hoạt để bắt đầu khóa.", bought: "Đã mua?",
    sPrice: "Giá", sPriceN: "mua một lần", sReq: "Yêu cầu", sReqN: "trở lên", sSize: "Dung lượng", sLang: "Ngôn ngữ",
    sLangN: "Tiếng Anh, tiếng Việt", sLic: "Giấy phép", sLicN: "máy Mac mỗi mã", sizeV: "3,4 MB",
    about: "Giới thiệu",
    about1: "Hầu hết app chặn đều có nút tắt, và lúc mất tập trung bạn sẽ bấm nó. AppLock không có nút đó. Khi đã khóa, app bị chặn đến hết giờ, kể cả khi bạn thoát AppLock, đổi giờ hệ thống hay khởi động lại máy.",
    f1: "Khóa một app chỉ với vài cú nhấp", f2: "Nhóm app, khóa nhiều nhóm cùng lúc, mỗi nhóm một thời hạn",
    f3: "Lịch khóa lặp lại hằng tuần", f4: "Vài phút chờ trước khi khóa, để hủy hoặc bắt đầu ngay",
    f5: "Đổi giờ hệ thống không rút ngắn thời gian khóa", f6: "Tiếng Anh và tiếng Việt",
    whatsNew: "Có gì mới", ver: "Phiên bản 1.0.0 · 21/12/2026", first: "Bản phát hành đầu tiên.",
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
    q2: "Tôi đổi máy Mac mới", a2: "Một mã dùng được trên 3 máy. Để trống một chỗ, mở AppLock › Cài đặt › Giấy phép › Gỡ kích hoạt trên máy cũ. Nếu không còn máy cũ, gỡ nó trong Quản lý giao dịch.",
    q3: "Tôi có thể kết thúc khóa sớm không?", a3: "Không. Đó chính là mục đích của AppLock: đã khóa thì chạy đến hết giờ, kể cả khi khởi động lại máy. Trong vài phút chờ trước khi khóa, bạn vẫn hủy được.",
    q4: "Gỡ AppLock thế nào?", a4: "Mở AppLock › Cài đặt › Gỡ cài đặt. Nút này dùng được khi không còn khóa hay lịch nào, và sẽ hỏi mật khẩu máy để gỡ dịch vụ hệ thống.",
    q5: "Tôi có được hoàn tiền không?", a5: "Gửi email cho chúng tôi từ email đã mua hàng, kèm thông tin đơn hàng, chúng tôi sẽ xử lý.",
    q6: "Hóa đơn ở đâu?", a6: "Biên lai và hóa đơn nằm trong Quản lý giao dịch. Polar là bên bán chính thức và lo phần thuế.",
    pTitle: "Quyền riêng tư", pLead: "Nói ngắn gọn: chúng tôi không theo dõi bạn, trên trang này hay trong app.",
    pSiteH: "Trang web này", pSite: "Không cookie, không phân tích, không quảng cáo. Lựa chọn ngôn ngữ chỉ lưu trong trình duyệt của bạn. Phông chữ tải từ Google Fonts.",
    pBuyH: "Mua hàng", pBuy: "Thanh toán chạy trên Polar, bên bán chính thức. Polar nhận email và thông tin thanh toán của bạn; chúng tôi thấy email và đơn hàng để hỗ trợ bạn.",
    pAppH: "AppLock", pApp: "AppLock không có tài khoản và không phân tích. Để kích hoạt và kiểm tra giấy phép, app gửi mã kích hoạt và đời máy Mac (ví dụ “Mac15,5”) tới Polar. Để tìm bản cập nhật, app tải một tệp từ GitHub. Khóa, nhóm và lịch của bạn chỉ nằm trên máy.",
    pMailH: "Email", pMail: "Nếu bạn gửi email hỗ trợ, chúng tôi chỉ dùng nội dung đó để trả lời bạn.",
    pUpdated: "Cập nhật lần cuối: 21/12/2026",
    nfTitle: "Không tìm thấy trang", nfBody: "Trang bạn tìm không có ở đây.", nfBack: "Về danh sách app",
  },
};

function getLang() {
  try { const s = localStorage.getItem("lang"); if (s === "en" || s === "vi") return s; } catch {}
  return (navigator.language || "").toLowerCase().startsWith("vi") ? "vi" : "en";
}

function applyLang(lang) {
  const t = STR[lang];
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const v = t[el.dataset.i18n];
    if (typeof v === "string") el.textContent = v;
  });
  document.querySelectorAll("[data-i18n-label]").forEach((el) => {
    const v = t[el.dataset.i18nLabel];
    if (typeof v === "string") el.setAttribute("aria-label", v);
  });
  document.querySelectorAll("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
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
    applyLang(b.dataset.lang);
  }));
  document.querySelectorAll("[data-portal]").forEach((a) => { a.href = PORTAL; });
  applyLang(getLang());
});
