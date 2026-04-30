const refreshTimer = new Map();

chrome.runtime.onInstalled.addListener((details) => {
  if (details.reason === chrome.runtime.OnInstalledReason.INSTALL) {
    console.debug("插件安装完成", details);
    chrome.storage.sync.set({
      link_query: ""
    });
    chrome.tabs.create({ url: "https://gitee.com/acgist/template" });
  } else if (details.reason === chrome.runtime.OnInstalledReason.UPDATE) {
    console.debug("插件更新完成", details);
    // chrome.tabs.create({ url: "https://gitee.com/acgist/template" });
  }
});

async function getCurrentTab() {
  return (await chrome.tabs.query({ active: true, currentWindow: true }))[0];
}

function getConfig(request, response) {
  chrome.storage.sync.get(["link_query"], (data) => {
    response(data);
  });
}

function setConfig(request, response) {
  const {
    link_query
  } = request;
  chrome.storage.sync.set({
    link_query: link_query
  });
}

async function tabsLoop(request, response) {
  const currentTab = await getCurrentTab();
  chrome.tabs.query({ currentWindow: true }, async (tabs) => {
    for (let tab of tabs) {
      chrome.tabs.update(tab.id, { active: true });
      await new Promise(resolve => setTimeout(resolve, 500));
    }
    chrome.tabs.update(currentTab.id, { active: true });
  });
}

function getNotificationIdByTabId(tabId) {
  for (let [id, timer] of refreshTimer) {
    if (timer.tabId === tabId) {
      return id;
    }
  }
  return null;
}

function closeRefreshTimer(notificationId) {
  if (refreshTimer.has(notificationId)) {
    const {
      timer,
    } = refreshTimer.get(notificationId);
    clearInterval(timer);
    refreshTimer.delete(notificationId);
    chrome.notifications.clear(notificationId);
  }
}

async function createRefreshTimer(request, response) {
  const {
    refresh_interval
  } = request;
  if (!refresh_interval || refresh_interval <= 0) {
    return;
  }
  const currentTab = await getCurrentTab();
  const tabId = currentTab.id;
  const tabTitle = currentTab.title;
  const notificationId = getNotificationIdByTabId(tabId);
  if (notificationId) {
    console.debug("关闭旧的定时刷新", notificationId);
    closeRefreshTimer(notificationId);
  }
  chrome.notifications.create("", {
    type: "basic",
    title: "定时刷新页面",
    iconUrl: "images/icon.png",
    message: `开始定时刷新页面 ${tabTitle}`,
    contextMessage: `每隔 ${refresh_interval}S 刷新一次页面 ${tabTitle}，点击通知可以关闭定时刷新。`,
  }, (id) => {
    const timer = setInterval(async () => {
      try {
        await chrome.tabs.reload(tabId);
      } catch (error) {
        console.error("刷新页面失败", error);
        closeRefreshTimer(id);
      }
    }, refresh_interval * 1000);
    refreshTimer.set(id, {
      id,
      timer,
      tabId,
    });
  });
}

async function clearRefreshTimer(request, response) {
  const currentTab = await getCurrentTab();
  const tabId = currentTab.id;
  const notificationId = getNotificationIdByTabId(tabId);
  if (notificationId) {
    closeRefreshTimer(notificationId);
  }
}

chrome.runtime.onMessage.addListener((request, sender, response) => {
  console.debug("收到消息", request, sender);
  if (request.action === "get_config") {
    getConfig(request, response);
  } else if (request.action === "set_config") {
    setConfig(request, response);
  } else if (request.action === "tabs_loop") {
    tabsLoop(request, response);
  } else if (request.action === "refresh_timer") {
    createRefreshTimer(request, response);
  } else if (request.action === "refresh_clear") {
    clearRefreshTimer(request, response);
  } else {
    // -
  }
  return true;
});

// chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
//  console.debug("页面状态变化", tabId, changeInfo.status, tab.url);
// });

chrome.notifications.onClicked.addListener((notificationId) => {
  console.debug("点击通知", notificationId);
  if (refreshTimer.has(notificationId)) {
    closeRefreshTimer(notificationId);
  }
});
