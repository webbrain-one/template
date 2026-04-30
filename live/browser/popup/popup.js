document.getElementById("link_mark").addEventListener("click", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const tabId = tabs[0].id;
    const linkQuery = document.getElementById("link_query").value;
    chrome.tabs.sendMessage(tabId, {
      action: "link_mark",
      query: linkQuery
    });
  });
});

document.getElementById("link_open").addEventListener("click", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const tabId = tabs[0].id;
    const linkQuery = document.getElementById("link_query").value;
    chrome.tabs.sendMessage(tabId, {
      action: "link_open",
      query: linkQuery
    });
  });
});

document.getElementById("link_query").addEventListener("blur", () => {
  chrome.runtime.sendMessage({
    action: "set_config",
    link_query: document.getElementById("link_query").value
  }, (response) => {
    console.debug("保存配置", response);
  });
});

document.getElementById("tabs_loop").addEventListener("click", () => {
  chrome.runtime.sendMessage({
    action: "tabs_loop",
  }, (response) => {
    console.debug("轮询标签", response);
  });
});

document.getElementById("video_fullscreen").addEventListener("click", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const tabId = tabs[0].id;
    chrome.tabs.sendMessage(tabId, {
      action: "video_fullscreen",
    });
  });
});

document.getElementById("refresh_timer").addEventListener("click", () => {
  chrome.runtime.sendMessage({
    action: "refresh_timer",
    refresh_interval: document.getElementById("refresh_interval").value
  }, (response) => {
    console.debug("定时刷新", response);
  });
});

document.getElementById("refresh_clear").addEventListener("click", () => {
  chrome.runtime.sendMessage({
    action: "refresh_clear",
  }, (response) => {
    console.debug("清除定时", response);
  });
});

chrome.runtime.sendMessage({ action: "get_config" }, (response) => {
  console.debug("获取配置", response);
  document.getElementById("link_query").value = response.link_query;
});
