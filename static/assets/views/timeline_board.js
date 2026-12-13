import { fmtCoord, fmtDeg, fmtKnots } from "../lib/ais_formatters.js";

export const TimelineBoardView = {
  name: "TimelineBoardView",
  props: { apiFetch: { type: Function, required: true } },
  data() {
    return { slots: [], draft: [], formal: [], summary: null, drafts: [], counts: null };
  },
  async mounted() {
    await this.reload();
  },
  methods: {
    fmtCoord,
    fmtDeg,
    fmtKnots,
    async reload() {
      const s = await this.apiFetch("/api/timeline/slots");
      if (s.ok) this.slots = s.items;
      const sum = await this.apiFetch("/api/timeline/summary");
      if (sum.ok) this.summary = sum;
      const d = await this.apiFetch("/api/timeline/tracks?layer=draft");
      if (d.ok) this.draft = d.items;
      const f = await this.apiFetch("/api/timeline/tracks?layer=formal");
      if (f.ok) this.formal = f.items;
      const a = await this.apiFetch("/api/assembly/drafts?limit=20");
      if (a.ok) {
        this.drafts = a.items;
        this.counts = a.counts;
      }
    },
    lampClass() {
      if (!this.summary || !this.summary.lamp) return "badge";
      return "badge " + (this.summary.lamp.display_green ? "ok" : "warn");
    },
  },
  template: `
  <div class="grid2">
    <div class="card">
      <h2>UTC 时隙册</h2>
      <table>
        <thead><tr><th>时隙</th><th>MMSI</th><th>类型</th><th>状态</th></tr></thead>
        <tbody>
          <tr v-for="row in slots" :key="row.slot_key">
            <td>{{ row.slot_key }}</td><td>{{ row.mmsi }}</td><td>{{ row.message_type }}</td><td>{{ row.status }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="card">
      <h2>航迹分层</h2>
      <p v-if="summary">
        正式 {{ summary.formal_count }} 点 · 草稿 {{ summary.draft_count }} 点
        <span :class="lampClass()" v-if="summary.lamp">
          {{ summary.lamp.state === 'gap_quarantine' ? '跳号草稿留证' : summary.lamp.label }}
        </span>
      </p>
      <h3>正式</h3>
      <table>
        <thead><tr><th>MMSI</th><th>纬</th><th>经</th><th>速</th><th>向</th></tr></thead>
        <tbody>
          <tr v-for="(row,idx) in formal" :key="'f'+idx">
            <td>{{ row.mmsi }}</td>
            <td>{{ fmtCoord(row.latitude) }}</td>
            <td>{{ fmtCoord(row.longitude) }}</td>
            <td>{{ fmtKnots(row.sog_knots) }}</td>
            <td>{{ fmtDeg(row.cog_deg) }}</td>
          </tr>
        </tbody>
      </table>
      <h3>草稿</h3>
      <table>
        <thead><tr><th>MMSI</th><th>纬</th><th>经</th><th>UTC</th></tr></thead>
        <tbody>
          <tr v-for="(row,idx) in draft" :key="'d'+idx">
            <td>{{ row.mmsi }}</td>
            <td>{{ fmtCoord(row.latitude) }}</td>
            <td>{{ fmtCoord(row.longitude) }}</td>
            <td>{{ row.utc_label }}</td>
          </tr>
        </tbody>
      </table>
      <h3>跳号草稿廊</h3>
      <p class="muted" v-if="counts">跳号/作废 {{ counts.quarantine_rows }} 条 · 真齐套 {{ counts.complete_rows }} 条</p>
      <table>
        <thead><tr><th>流键</th><th>状态</th><th>期望</th><th>实收</th></tr></thead>
        <tbody>
          <tr v-for="row in drafts" :key="row.seq_key">
            <td>{{ row.seq_key }}</td>
            <td><span class="badge" :class="row.complete ? 'ok' : 'warn'">{{ row.complete ? '齐套' : row.status }}</span></td>
            <td>{{ row.expected_num }}</td>
            <td>{{ row.gap_at }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>`,
};
