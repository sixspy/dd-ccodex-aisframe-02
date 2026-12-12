import { fmtCoord, fmtDeg, fmtKnots } from "../lib/ais_formatters.js";

export const TimelineBoardView = {
  name: "TimelineBoardView",
  props: { apiFetch: { type: Function, required: true } },
  data() {
    return { slots: [], draft: [], formal: [] };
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
      const d = await this.apiFetch("/api/timeline/tracks?layer=draft");
      if (d.ok) this.draft = d.items;
      const f = await this.apiFetch("/api/timeline/tracks?layer=formal");
      if (f.ok) this.formal = f.items;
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
    </div>
  </div>`,
};