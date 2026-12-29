// 이메일 복사 버튼
{
  const button = document.getElementById("copy");
  button.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText("huh2815@naver.com"); button.textContent = "복사했습니다"; }
    catch { button.textContent = "길게 눌러 복사해 주세요"; }
    setTimeout(() => { button.textContent = "복사"; }, 2000);
  });
}
