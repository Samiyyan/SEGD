(function () {
  "use strict";

  const runtime = window.SEGDRuntime = {
    canvas: null,
    ctx: null,
    vars: { score: 0 },
    objects: new Map(),
    byKind: new Map(),
    handlers: new Map(),
    keys: new Set(),
    mouse: { down: false, x: 0, y: 0 },
    mouseDown: false,
    labels: [],
    paused: false,
    ended: false,
    started: false,
    music: null,
    config: { title: "SEGD Game", width: 960, height: 540, fps: 60, background: "#1b1f2a" },
    images: new Map(),

    configure(config) {
      Object.assign(this.config, config);
      document.title = this.config.title;
      this.canvas = document.getElementById("game");
      this.canvas.width = this.config.width;
      this.canvas.height = this.config.height;
      this.ctx = this.canvas.getContext("2d");
    },

    set(name, value) {
      this.vars[name] = value;
      return value;
    },

    make(name, options) {
      const object = {
        name, kind: options.kind || "object",
        x: Number(options.x) || 0, y: Number(options.y) || 0,
        width: Number(options.width) || 32, height: Number(options.height) || 32,
        color: options.color || "#58a6ff", image: options.image || null,
        visible: true, vx: 0, vy: 0, speed: 180, gravity: 0, health: 100,
      };
      window.runtime = runtime;
      this.objects.set(name, object);
      if (!this.byKind.has(object.kind)) this.byKind.set(object.kind, []);
      this.byKind.get(object.kind).push(object);
      if (object.image) {
        const image = new Image();
        image.src = object.image;
        this.images.set(object.image, image);
      }
      return object;
    },

    delete(name) {
      const object = this.objects.get(name);
      if (!object) return;
      this.objects.delete(name);
      const list = this.byKind.get(object.kind);
      if (list) this.byKind.set(object.kind, list.filter((item) => item !== object));
    },

    visible(name, value) {
      const object = this.objects.get(name);
      if (object) object.visible = value;
    },

    objectProperty(name, property, value) {
      const object = this.objects.get(name);
      if (!object) return;
      const key = property === "position x" ? "x" : property === "position y" ? "y" : property;
      if (["x", "y", "width", "height", "speed", "gravity", "vx", "vy", "health"].includes(key)) value = Number(value);
      object[key] = value;
    },

    move(name, direction, amount) {
      const object = this.objects.get(name);
      if (!object) return;
      const step = Number(amount) || 0;
      if (direction === "left") object.x -= step;
      if (direction === "right") object.x += step;
      if (direction === "up") object.y -= step;
      if (direction === "down") object.y += step;
    },

    jump(name, force) {
      const object = this.objects.get(name);
      if (object) object.vy = -Math.abs(Number(force) || 500);
    },

    health(name, amount, operation) {
      const object = this.objects.get(name);
      if (!object) return;
      if (operation === "set") object.health = Number(amount);
      if (operation === "add") object.health += Number(amount);
      if (operation === "subtract") object.health -= Number(amount);
    },

    touches(aName, bName) {
      const a = this.objects.get(aName);
      const b = this.objects.get(bName);
      if (!a || !b || !a.visible || !b.visible) return false;
      return a.x < b.x + b.width && a.x + a.width > b.x &&
             a.y < b.y + b.height && a.y + a.height > b.y;
    },

    wall(direction) {
      return false;
    },

    keyDown(key) {
      const aliases = {
        left: "ArrowLeft", right: "ArrowRight", up: "ArrowUp", down: "ArrowDown",
        space: "Space", w: "KeyW", a: "KeyA", s: "KeyS", d: "KeyD"
      };
      return this.keys.has(aliases[key.toLowerCase()] || key);
    },

    on(name, args, callback) {
      const key = name + ":" + JSON.stringify(args);
      if (!this.handlers.has(key)) this.handlers.set(key, []);
      this.handlers.get(key).push(callback);
    },

    fire(name, args = []) {
      const exact = name + ":" + JSON.stringify(args);
      for (const [key, callbacks] of this.handlers) {
        if (key === exact || key.startsWith(name + ":")) {
          callbacks.forEach((callback) => callback(...args));
        }
      }
    },

    display(text, x, y, size, color) {
      this.labels.push({ text: String(text), x: Number(x) || 0, y: Number(y) || 0,
                         size: Number(size) || 24, color: color || "white" });
    },

    playSound(path) {
      const audio = new Audio(path);
      audio.play().catch(() => {});
    },

    playMusic(path) {
      this.stopMusic();
      this.music = new Audio(path);
      this.music.loop = true;
      this.music.play().catch(() => {});
    },

    stopMusic() {
      if (this.music) {
        this.music.pause();
        this.music = null;
      }
    },

    volume(value) {
      const volume = Math.max(0, Math.min(1, Number(value) || 0));
      if (this.music) this.music.volume = volume;
      document.querySelectorAll("audio").forEach((audio) => { audio.volume = volume; });
    },

    wait(seconds, callback) {
      window.setTimeout(callback, (Number(seconds) || 0) * 1000);
    },

    pause() { this.paused = true; },
    resume() { this.paused = false; },
    end() { this.ended = true; },
    restart() { window.location.reload(); },

    update(delta) {
      if (this.paused || this.ended) return;
      for (const object of this.objects.values()) {
        if (object.gravity) {
          object.vy += object.gravity * delta;
          object.x += object.vx * delta;
          object.y += object.vy * delta;
        }
      }
      this.fire("update");
      for (const a of this.objects.values()) {
        for (const b of this.objects.values()) {
          if (a !== b && this.touches(a.name, b.name)) {
            this.fire("collision", [a.name, b.name]);
          }
        }
      }
    },

    draw() {
      const ctx = this.ctx;
      ctx.fillStyle = this.config.background;
      ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
      for (const object of this.objects.values()) {
        if (!object.visible) continue;
        if (object.image) {
          const image = this.images.get(object.image);
          if (image && image.complete) ctx.drawImage(image, object.x, object.y, object.width, object.height);
          else this.drawBox(object);
        } else {
          this.drawBox(object);
        }
      }
      for (const label of this.labels) {
        ctx.fillStyle = label.color;
        ctx.font = `${label.size}px Arial, sans-serif`;
        ctx.fillText(label.text, label.x, label.y);
      }
    },

    drawBox(object) {
      this.ctx.fillStyle = object.color;
      this.ctx.fillRect(object.x, object.y, object.width, object.height);
    },
  };

  window.addEventListener("keydown", (event) => {
    runtime.keys.add(event.code);
    runtime.fire("key", [event.code]);
    if (["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"].includes(event.code)) event.preventDefault();
  });
  window.addEventListener("keyup", (event) => runtime.keys.delete(event.code));

  const canvasMouse = () => document.getElementById("game");
  window.addEventListener("mousedown", (event) => {
    runtime.mouseDown = true;
    runtime.fire("mouse", ["down"]);
  });
  window.addEventListener("mouseup", () => { runtime.mouseDown = false; runtime.fire("mouse", ["up"]); });
  window.addEventListener("mousemove", (event) => {
    const rect = canvasMouse().getBoundingRect ? canvasMouse().getBoundingRect() : canvasMouse().getBoundingClientRect();
    runtime.mouse.x = event.clientX - rect.left;
    runtime.mouse.y = event.clientY - rect.top;
  });

  let previous = performance.now();
  function frame(now) {
    const delta = Math.min((now - previous) / 1000, 0.05);
    previous = now;
    runtime.update(delta);
    runtime.draw();
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  window.SEGD_READY = runtime;
})();
