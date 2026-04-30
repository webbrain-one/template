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
    if (node.href && node.href !== "#") {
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
  const nodes = document.querySelectorAll(query);
  if (nodes.length <= 0) {
    return;
  }
  if (nodes.length >= 32 && !confirm(`确认打开全部 ${nodes.length} 个链接吗？`)) {
    return;
  }
  nodes.forEach((node) => {
    if (node.href && node.href !== "#") {
      window.open(node.href, "_blank");
    }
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
