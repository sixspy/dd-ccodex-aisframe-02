import { VdmIngestView } from "./views/vdm_ingest.js";
import { TimelineBoardView } from "./views/timeline_board.js";
import { RadarPlotView } from "./views/radar_plot.js";
import { BitregistryShelfView } from "./views/bitregistry_shelf.js";

const { createApp } = Vue;

createApp({
  components: { VdmIngestView, TimelineBoardView, RadarPlotView, BitregistryShelfView },
  data() {
    return {
      authed: false,
      profile: null,
      tab: "ingest",
      login: "ais01",
      password: "ais01",
      loginMsg: "",
    };
  },
  async mounted() {
    const me = await this.apiFetch("/api/auth/me");
    if (me.ok) {
      this.authed = true;
      this.profile = me.profile;
    }
  },
  methods: {
    async apiFetch(url) {
      const res = await fetch(url, { credentials: "include" });
      if (res.status === 401) {
        this.authed = false;
        return { ok: false };
      }
      return res.json();
    },
    async doLogin() {
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ login: this.login, password: this.password }),
        credentials: "include",
      });
      const data = await res.json();
      if (!data.ok) {
        this.loginMsg = data.message || "登录失败";
        return;
      }
      this.authed = true;
      this.profile = data.profile;
      this.loginMsg = "";
    },
  },
  template: `
  <div class="shell">
    <template v-if="!authed">
      <div class="card login-box">
        <h2>岸台登录</h2>
        <label>账号</label>
        <input v-model="login" />
        <label>口令</label>
        <input type="password" v-model="password" />
        <button class="primary" style="margin-top:0.75rem;width:100%" @click="doLogin">进入</button>
        <p class="muted">{{ loginMsg }}</p>
      </div>
    </template>
    <template v-else>
      <header class="hdr">
        <h1>AIS 帧岸台实验室</h1>
        <span class="muted">{{ profile?.display_name }}（{{ profile?.login }}）</span>
      </header>
      <nav class="tabs">
        <button class="tab" :class="{active: tab==='ingest'}" @click="tab='ingest'">VDM 摄入</button>
        <button class="tab" :class="{active: tab==='timeline'}" @click="tab='timeline'">时隙航迹</button>
        <button class="tab" :class="{active: tab==='plot'}" @click="tab='plot'">雷达绘图</button>
        <button class="tab" :class="{active: tab==='registry'}" @click="tab='registry'">比特场登记</button>
      </nav>
      <vdm-ingest-view v-if="tab==='ingest'" :api-fetch="apiFetch" />
      <timeline-board-view v-else-if="tab==='timeline'" :api-fetch="apiFetch" />
      <radar-plot-view v-else-if="tab==='plot'" :api-fetch="apiFetch" />
      <bitregistry-shelf-view v-else :api-fetch="apiFetch" />
    </template>
  </div>
  `,
}).mount("#app");