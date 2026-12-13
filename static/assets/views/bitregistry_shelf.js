export const BitregistryShelfView = {
  name: "BitregistryShelfView",
  props: { apiFetch: { type: Function, required: true } },
  data() {
    return { faults: [], registry: [], stats: null, reports: [], policy: null };
  },
  async mounted() {
    const f = await this.apiFetch("/api/bitregistry/faults");
    if (f.ok) this.faults = f.items;
    const r = await this.apiFetch("/api/fields/registry?limit=24");
    if (r.ok) {
      this.registry = r.items;
      this.stats = r.stats;
    }
    const n = await this.apiFetch("/api/bitregistry/narratives");
    if (n.ok) this.reports = n.items;
    const p = await this.apiFetch("/api/policy/frag-skip");
    if (p.ok) this.policy = p.current;
  },
  template: `
  <div class="grid2">
    <div class="card">
      <h2>比特场登记 · 畸形切口</h2>
      <table>
        <thead><tr><th>#</th><th>登记带</th><th>标题</th><th>接线</th></tr></thead>
        <tbody>
          <tr v-for="row in faults" :key="row.slug">
            <td>{{ row.cut_id }}</td>
            <td>0x{{ row.field_reg_id.toString(16).toUpperCase() }}</td>
            <td>{{ row.title }}</td>
            <td>{{ row.wired ? '已接' : '空桩' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="card">
      <h2>切口 02 · 跳号断片口径</h2>
      <p class="muted" v-if="policy">
        当前口径：<span class="badge" :class="policy.decided ? 'ok' : 'warn'">{{ policy.label }}</span>
        <span v-if="policy.decided">（{{ policy.decided_by }} 拍板，不得改口）</span>
      </p>
      <p class="muted">
        分片序号跳变时，甲口径整批连坐拒拼；乙口径跳号分片剥入草稿廊留证计数，
        合规多片照常升正式册。三面（分片定序、航迹册、拼装状态灯）同时按选定口径收口。
      </p>
      <h3>叙事</h3>
      <ul class="muted" style="padding-left:1.1rem">
        <li v-for="row in reports.slice(1,2)" :key="row.slug">{{ row.paragraph }}</li>
      </ul>
    </div>
    <div class="card">
      <h2>登记表抽样</h2>
      <p class="muted" v-if="stats">共 {{ stats.row_count }} 槽 · 类型 {{ stats.message_types.join(', ') }}</p>
      <table>
        <thead><tr><th>键</th><th>类型</th><th>槽</th><th>标签</th></tr></thead>
        <tbody>
          <tr v-for="row in registry" :key="row.field_key">
            <td>{{ row.field_key }}</td><td>{{ row.message_type }}</td><td>{{ row.slot_index }}</td><td>{{ row.label_cn }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>`,
};