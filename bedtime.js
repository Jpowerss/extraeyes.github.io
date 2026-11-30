const library = document.querySelector(".library");
const nav = library.querySelector(".scene-nav");
const tabs = [...nav.querySelectorAll("a")];
const panels = tabs.map(tab => document.querySelector(tab.hash));

function show(index) {
  tabs.forEach((tab, i) => {
    const active = i === index;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    panels[i].hidden = !active;
  });
}

nav.setAttribute("role", "tablist");
tabs.forEach((tab, index) => {
  const panel = panels[index];
  tab.setAttribute("role", "tab");
  tab.setAttribute("aria-controls", panel.id);
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", tab.id);
  panel.tabIndex = 0;
  tab.addEventListener("click", event => {
    event.preventDefault();
    show(index);
  });
  tab.addEventListener("keydown", event => {
    const keys = {
      ArrowLeft: (index + tabs.length - 1) % tabs.length,
      ArrowRight: (index + 1) % tabs.length,
      Home: 0,
      End: tabs.length - 1
    };
    if (!(event.key in keys)) return;
    event.preventDefault();
    show(keys[event.key]);
    tabs[keys[event.key]].focus();
  });
});
show(Math.max(0, tabs.findIndex(tab => tab.hash === location.hash)));
library.classList.add("enhanced");

const samples = [...document.querySelectorAll(".sample audio")];
samples.forEach(sample => {
  sample.addEventListener("play", () => {
    for (const other of samples) {
      if (other !== sample && !other.paused) other.pause();
    }
  });
});
