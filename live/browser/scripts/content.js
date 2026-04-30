function initContentScript() {
  chrome.runtime.sendMessage({ action: "get_config" }, (response) => {
    console.debug("获取配置", response);
  });
}

function linkMark(request, response) {
  const {
    query
  } = request;
  let index = 0;
  document.querySelectorAll(query).forEach((node) => {
    if (
      node.href &&
      (
        node.href.split(location.pathname).length == 1 ||
        node.href.split(location.pathname)[1].charAt(0) !== "#")
    ) {
      ++index;
      node.style.color = "red";
      node.style.backgroundColor = "yellow";
    }
  });
  alert(`共标记 ${index} 个链接`);
}

function linkOpen(request, response) {
  const {
    query
  } = request;
  const hrefs = [];
  document.querySelectorAll(query).forEach((node) => {
    if (
      node.href &&
      (
        node.href.split(location.pathname).length == 1 ||
        node.href.split(location.pathname)[1].charAt(0) !== "#")
    ) {
      hrefs.push(node.href);
    }
  });
  if (hrefs.length >= 32 && !confirm(`确认打开全部 ${hrefs.length} 个链接吗？`)) {
    return;
  }
  hrefs.forEach(href => {
    window.open(href, "_blank");
  });
}

function videoFullscreen(request, response) {
  document.querySelectorAll("video").forEach(video => {
    if (!video.paused && !video.ended && video.readyState > 0) {
      // video.requestFullscreen();
      video.style.position = "fixed";
      video.style.top = "0";
      video.style.left = "0";
      video.style.width = "100vw";
      video.style.height = "100vh";
      video.style.zIndex = "999999";
      video.style.border = "none";
      video.style.margin = "0";
      video.style.padding = "0";
      video.style.objectFit = "cover";
      video.style.boxSizing = "border-box";
    }
  });
}

chrome.runtime.onMessage.addListener((request, sender, response) => {
  console.debug("收到消息", request, sender);
  if (request.action === "link_mark") {
    linkMark(request, response)
  } else if (request.action === "link_open") {
    linkOpen(request, response);
  } else if (request.action === "video_fullscreen") {
    videoFullscreen(request, response);
  } else {
  }
  return true;
});

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initContentScript);
} else {
  initContentScript();
}
