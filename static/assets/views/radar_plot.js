import { fmtCoord, fmtDeg, fmtKnots } from "../lib/ais_formatters.js";

export const RadarPlotView = {
  name: "RadarPlotView",
  props: { apiFetch: { type: Function, required: true } },
  data() {
    return { items: [], policy: null, previewLine: "", decodeMsg: "", decoded: null };
  },
  async mounted() {
    await this.loadBoard();
  },
  methods: {
    fmtCoord,
    fmtDeg,
    fmtKnots,
    async loadBoard() {
      const res = await this.apiFetch("/api/plot/board");
      if (res.ok) {
        this.items = res.items;
        this.policy = res.policy;
      }
    },
    async decodeOne() {
      const fd = new FormData();
      fd.append("line", this.previewLine);
      fd.append("strict_crc", "true");
      const res = await fetch("/api/decode/preview", { method: "POST", body: fd, credentials: "include" });
      const data = await res.json();
      if (!data.ok) {
        this.decodeMsg = data.message;
        this.decoded = null;
        return;
      }
      this.decodeMsg = "解码完成";
      this.decoded = data.decoded;
    },
  },
  template: `
  <div class="card">
    <h2>雷达绘图板</h2>
    <p v-if="policy">
      队列 {{ policy.count }} / 配额 {{ policy.quota }}
      <span class="badge" :class="policy.display_green ? 'ok' : 'warn'">
        {{ policy.display_green ? '可绘' : '超限' }}
      </span>
    </p>
    <table>
      <thead><tr><th>层</th><th>MMSI</th><th>纬</th><th>经</th><th>速</th><th>向</th></tr></thead>
      <tbody>
        <tr v-for="(row, idx) in items" :key="idx">
          <td>{{ row.layer }}</td><td>{{ row.mmsi }}</td>
          <td>{{ fmtCoord(row.latitude) }}</td><td>{{ fmtCoord(row.longitude) }}</td>
          <td>{{ fmtKnots(row.sog_knots) }}</td><td>{{ fmtDeg(row.cog_deg) }}</td>
        </tr>
      </tbody>
    </table>
    <h3>单行解码预览</h3>
    <textarea v-model="previewLine" rows="3" style="width:100%"></textarea>
    <button class="primary" style="margin-top:0.5rem" @click="decodeOne">解码</button>
    <p class="muted">{{ decodeMsg }}</p>
    <pre v-if="decoded" style="white-space:pre-wrap;font-size:0.85rem">{{ decoded }}</pre>
  </div>`,
};