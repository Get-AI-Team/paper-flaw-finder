{
  const labels = JSON.parse(document.querySelector('#text').textContent);
  const prompt = document.querySelector('#prompt');
  const live = document.querySelector('#live');

  /**
   * 复制页面显示的安装指令，受限浏览器中改为选中原文供手动复制。
   * @param {HTMLButtonElement} button 触发复制的按钮。
   * @returns {Promise<void>} 在复制或选中原文后完成。
   */
  async function copyPrompt(button) {
    const label = button.querySelector('span');
    const original = label.textContent;
    button.disabled = true;
    try {
      await navigator.clipboard.writeText(prompt.textContent.trim());
      label.textContent = labels.copied;
    } catch {
      // 部分内置浏览器禁止访问剪贴板，仍可从正文复制。
      prompt.scrollIntoView({ block: 'center' });
      window.getSelection().selectAllChildren(prompt);
      label.textContent = labels.failed;
    }
    live.textContent = label.textContent;
    setTimeout(() => {
      label.textContent = original;
      button.disabled = false;
      live.textContent = '';
    }, 2400);
  }

  for (const button of document.querySelectorAll('.copy')) {
    button.addEventListener('click', () => copyPrompt(button));
  }
}
