/* Zero-dependency HTML5 Canvas CEFR Viral Share Card Generator */
(function () {
  window.downloadCEFRShareCard = async function (opts) {
    const {
      skill = "CEFR MULTILEVEL",
      level = "B2",
      score = "60",
      maxScore = "75",
      userName = "Talaba",
      subtitle = "Milliy Sertifikat Tayyorgarlik"
    } = opts || {};

    const W = 1080, H = 600;
    const canvas = document.createElement("canvas");
    canvas.width = W;
    canvas.height = H;
    const ctx = canvas.getContext("2d");

    // Background gradient
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, "#090d16");
    bg.addColorStop(0.55, "#111c33");
    bg.addColorStop(1, "#0b2436");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    // Subtle decorative glow circles
    const g1 = ctx.createRadialGradient(880, 130, 10, 880, 130, 320);
    g1.addColorStop(0, "rgba(56, 189, 248, 0.25)");
    g1.addColorStop(1, "rgba(56, 189, 248, 0)");
    ctx.fillStyle = g1;
    ctx.fillRect(0, 0, W, H);

    const g2 = ctx.createRadialGradient(200, 500, 10, 200, 500, 280);
    g2.addColorStop(0, "rgba(163, 230, 53, 0.18)");
    g2.addColorStop(1, "rgba(163, 230, 53, 0)");
    ctx.fillStyle = g2;
    ctx.fillRect(0, 0, W, H);

    // Border frame
    ctx.strokeStyle = "rgba(56, 189, 248, 0.45)";
    ctx.lineWidth = 4;
    ctx.strokeRect(24, 24, W - 48, H - 48);

    // Header badge
    ctx.fillStyle = "rgba(56, 189, 248, 0.15)";
    ctx.fillRect(64, 60, 340, 42);
    ctx.fillStyle = "#38bdf8";
    ctx.font = "bold 20px sans-serif";
    ctx.fillText("LEVI · MILLIY SERTIFIKAT", 82, 88);

    // Skill & Subtitle
    ctx.fillStyle = "#94a3b8";
    ctx.font = "600 22px sans-serif";
    ctx.fillText(String(skill).toUpperCase() + " · " + subtitle, 64, 150);

    // User Name
    ctx.fillStyle = "#f8fafc";
    ctx.font = "bold 44px sans-serif";
    ctx.fillText(String(userName).slice(0, 28), 64, 215);

    // Divider
    ctx.fillStyle = "rgba(255, 255, 255, 0.12)";
    ctx.fillRect(64, 250, 520, 2);

    // Big Score
    ctx.fillStyle = "#cbd5e1";
    ctx.font = "600 22px sans-serif";
    ctx.fillText("TO'PLANGAN BALL", 64, 305);

    ctx.fillStyle = "#a3e635";
    ctx.font = "bold 92px sans-serif";
    ctx.fillText(String(score), 64, 400);
    const sw = ctx.measureText(String(score)).width;
    ctx.fillStyle = "#64748b";
    ctx.font = "bold 40px sans-serif";
    ctx.fillText(" / " + maxScore, 72 + sw, 400);

    // Level Box on the right
    ctx.fillStyle = "rgba(15, 23, 42, 0.85)";
    ctx.fillRect(720, 145, 290, 280);
    ctx.strokeStyle = "#a3e635";
    ctx.lineWidth = 4;
    ctx.strokeRect(720, 145, 290, 280);

    ctx.fillStyle = "#94a3b8";
    ctx.font = "bold 20px sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("CEFR DARAJA", 865, 200);

    ctx.fillStyle = "#ffffff";
    ctx.font = "bold 126px sans-serif";
    ctx.fillText(String(level), 865, 345);

    ctx.fillStyle = "#38bdf8";
    ctx.font = "bold 18px sans-serif";
    ctx.fillText("TASDIQLANGAN NATIJA", 865, 395);
    ctx.textAlign = "left";

    // Footer
    ctx.fillStyle = "#64748b";
    ctx.font = "500 20px sans-serif";
    const today = new Date().toISOString().slice(0, 10);
    ctx.fillText("Sana: " + today + "  ·  cefr-platform-04tc.onrender.com", 64, 525);

    const filename = "cefr-" + String(skill).toLowerCase().replace(/[^a-z0-9]+/g, "-") + "-" + level + ".png";
    canvas.toBlob(async function (blob) {
      if (!blob) return;
      const file = new File([blob], filename, { type: "image/png" });
      if (navigator.canShare && navigator.canShare({ files: [file] })) {
        try {
          await navigator.share({ files: [file], title: "Mening CEFR Natijam: " + level + " (" + score + "/" + maxScore + ")" });
          return;
        } catch (e) {}
      }
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 4000);
    }, "image/png");
  };
})();
