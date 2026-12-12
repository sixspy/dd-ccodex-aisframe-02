export const BitregistryShelfView = {
  name: "BitregistryShelfView",
  props: { apiFetch: { type: Function, required: true } },
  data() {
    return { faults: [], registry: [], stats: null };
  },
  async mounted() {
    const f = await this.apiFetch("/api/bitregistry/faults");
    if (f.ok) this.faults = f.items;
    const r = await this.apiFetch("/api/fields/registry?limit=24");
    if (r.ok) {
      this.registry = r.items;
      this.stats = r.stats;
    }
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