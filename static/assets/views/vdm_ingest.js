export const VdmIngestView = {
  name: "VdmIngestView",
  props: { apiFetch: { type: Function, required: true } },
  data() {
    return {
      sourceName: "岸台批测",
      strictCrc: true,
      uploadMsg: "",
      uploadDetail: null,
      jobs: [],
      recentMsgs: [],
      policy: null,
      policyOptions: [],
      policyMsg: "",
      lamp: null,
      drafts: [],
      draftCounts: null,
      batches: [],
      memory: null,
      busy: false,
    };
  },
  async mounted() {
    await this.refresh();
  },
  methods: {
    async refresh() {
      const p = await this.apiFetch("/api/policy/frag-skip");
      if (p.ok) {
        this.policy = p.current;
        this.policyOptions = p.options;
      }
      const j = await this.apiFetch("/api/ingest/jobs");
      if (j.ok) this.jobs = j.items;
      const m = await this.apiFetch("/api/messages/recent");
      if (m.ok) this.recentMsgs = m.items;
      const d = await this.apiFetch("/api/assembly/drafts");
      if (d.ok) {
        this.drafts = d.gap_items || d.items;
        this.draftCounts = d.counts;
        this.lamp = d.lamp;
        this.memory = d.memory;
        this.batches = d.batches || [];
        if (d.policy) {
          this.policy = d.policy;
        }
      }
      if (!this.lamp) {
        const l = await this.apiFetch("/api/assembly/lamp");
        if (l.ok) this.lamp = l;
      }
    },
    async decidePolicy(policy) {
      if (this.policy && this.policy.decided) {
        this.policyMsg = "口径已拍板，不得改口";
        return;
      }
      const res = await fetch("/api/policy/frag-skip", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ policy }),
        credentials: "include",
      });
      const data = await res.json();
      this.policyMsg = data.message || "";
      if (data.current) this.policy = data.current;
      await this.refresh();
    },
    async onFile(ev) {
      const file = ev.target.files?.[0];
      if (!file) return;
      this.busy = true;
      const fd = new FormData();
      fd.append("source_name", this.sourceName);
      fd.append("strict_crc", this.strictCrc ? "true" : "false");
      fd.append("file", file);
      const res = await fetch("/api/ingest/upload", { method: "POST", body: fd, credentials: "include" });
      const data = await res.json();
      this.busy = false;
      if (!data.ok) {
        this.uploadMsg = data.message || "上传失败";
        this.uploadDetail = null;
      } else {
        const o = data.outcome;
        this.uploadMsg =
          `作业 ${o.job_key}：升正式 ${o.formal_added} 条，跳号流 ${o.gap_streams} 条，` +
          `失败 ${o.fail_count} 行`;
        this.uploadDetail = o;
        if (data.lamp) this.lamp = data.lamp;
      }
      await this.refresh();
    },
    surfaceName(key) {
      return {
        fragment_ordering: "分片定序面",
        track_book: "时隙航迹册",
        assembly_lamp: "拼装状态灯",
      }[key] || key;
    },
    lampClass() {
      if (!this.lamp) return "badge";
      return "badge " + (this.lamp.display_green ? "ok" : "warn");
    },
    lampText() {
      if (!this.lamp) return "—";
      if (this.lamp.state === "gap_quarantine") return "跳号草稿留证（不可升册）";
      if (this.lamp.state === "pending") return "在途未齐套";
      return "无跳号断片";
    },
  },
  template: `
  <div>
    <div class="card">
      <h2>跳号断片口径 · 岸台拍板</h2>
      <p class="muted">
        多片 VDM 检出分片序号跳变时，本岸台只执行一种口径；一经拍板落库，不再改口。
      </p>
      <p>
        当前口径：
        <span class="badge" :class="policy && policy.decided ? 'ok' : 'warn'">
          {{ policy ? policy.label : '未读取' }}
        </span>
        <span class="muted" v-if="policy && policy.decided">
          （{{ policy.decided_by }} 于 {{ policy.decided_at }} 拍板）
        </span>
        <span class="muted" v-else>（尚未落库，冷启动默认按乙路径）</span>
      </p>
      <div style="display:flex;gap:0.5rem;flex-wrap:wrap">
        <button
          v-for="opt in policyOptions" :key="opt.policy"
          class="primary"
          :disabled="policy && policy.decided"
          @click="decidePolicy(opt.policy)">
          {{ opt.label }}
        </button>
      </div>
      <p v-if="policyMsg" class="muted">{{ policyMsg }}</p>
    </div>

    <div class="card">
      <h2>拼装状态灯</h2>
      <p>
        <span :class="lampClass()">{{ lampText() }}</span>
        <span class="muted" v-if="lamp">
          跳号草稿 {{ lamp.quarantine_rows }} 条 · 真齐套 {{ lamp.complete_rows }} 条 ·
          在途桶 {{ lamp.pending_buckets }}
        </span>
      </p>
      <p class="muted" v-if="lamp && lamp.state === 'gap_quarantine'">
        跳号草稿只留证计数，永不点成完成齐套；正式航迹册只收齐套拼装的电文。
      </p>
      <div v-if="lamp && lamp.surfaces">
        <p class="muted">三面收口（缺一面即不放行）：</p>
        <ul class="muted" style="padding-left:1.1rem">
          <li v-for="(s, key) in lamp.surfaces" :key="key">
            <span class="badge" :class="s.ok ? 'ok' : 'warn'">{{ s.ok ? '合规' : '未过' }}</span>
            {{ surfaceName(key) }} · {{ s.detail }}
          </li>
        </ul>
      </div>
      <p v-if="memory">
        拼装缓冲：峰 {{ memory.peak_buckets }}/{{ memory.cap_buckets }} 桶 ·
        峰 {{ memory.peak_parts }}/{{ memory.cap_parts }} 片
        <span class="badge" :class="memory.within_cap ? 'ok' : 'warn'">
          {{ memory.within_cap ? '当班上限内' : '越上限' }}
        </span>
      </p>
    </div>

    <div class="card">
      <h2>VDM 摄入信道</h2>
      <p class="muted">上传岸台录波（如 AIS-FRG-02）。跳号断片按上方口径处置。</p>
      <div class="grid2">
        <div>
          <label>来源名称</label>
          <input v-model="sourceName" />
          <label style="margin-top:0.5rem;display:block">
            <input type="checkbox" v-model="strictCrc" /> 严格 NMEA 校验
          </label>
          <div style="margin-top:0.75rem">
            <input type="file" accept=".txt,text/plain" @change="onFile" />
          </div>
          <p v-if="uploadMsg" class="muted">{{ uploadMsg }}</p>
          <div v-if="uploadDetail">
            <p class="muted">
              结局：{{ uploadDetail.outcome_kind }} ·
              口径 {{ uploadDetail.policy }} ·
              正式册 +{{ uploadDetail.formal_added }} ·
              草稿廊 +{{ uploadDetail.quarantined_streams }}
            </p>
            <ul class="muted" style="padding-left:1.1rem">
              <li v-for="(n, i) in uploadDetail.notes" :key="i">{{ n }}</li>
            </ul>
          </div>
        </div>
        <div>
          <h3 style="margin-top:0">近期作业</h3>
          <table>
            <thead><tr><th>作业</th><th>行</th><th>成</th><th>败</th></tr></thead>
            <tbody>
              <tr v-for="j in jobs" :key="j.job_key">
                <td>{{ j.job_key }}</td><td>{{ j.line_count }}</td><td>{{ j.ok_count }}</td><td>{{ j.fail_count }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="card">
      <h2>拼装草稿廊 · 跳号留证</h2>
      <p class="muted" v-if="draftCounts">
        共 {{ draftCounts.total }} 条 · 跳号/作废 {{ draftCounts.quarantine_rows }} 条 ·
        真齐套 {{ draftCounts.complete_rows }} 条
      </p>
      <table>
        <thead>
          <tr><th>流键</th><th>信道</th><th>总片</th><th>期望</th><th>实收</th><th>状态</th><th>次数</th></tr>
        </thead>
        <tbody>
          <tr v-for="row in drafts" :key="row.seq_key">
            <td>{{ row.seq_key }}</td>
            <td>{{ row.channel }}</td>
            <td>{{ row.total_frag }}</td>
            <td>{{ row.expected_num }}</td>
            <td>{{ row.gap_at }}</td>
            <td>
              <span class="badge" :class="row.complete ? 'ok' : 'warn'">
                {{ row.complete ? '齐套' : row.status }}
              </span>
            </td>
            <td>{{ row.occurrences }}</td>
          </tr>
        </tbody>
      </table>
      <h3>跳号批次定案</h3>
      <table>
        <thead><tr><th>作业</th><th>口径</th><th>跳号流</th><th>正式册增量</th></tr></thead>
        <tbody>
          <tr v-for="b in batches" :key="b.job_key">
            <td>{{ b.job_key }}</td>
            <td>{{ b.policy }}</td>
            <td>{{ b.gap_streams }}</td>
            <td>{{ b.formal_added }}</td>
          </tr>
        </tbody>
      </table>
      <h3>最新解码册</h3>
      <table>
        <thead><tr><th>序</th><th>信道</th><th>类型</th><th>MMSI</th><th>状态</th></tr></thead>
        <tbody>
          <tr v-for="row in recentMsgs" :key="row.id">
            <td>{{ row.seq_key }}</td><td>{{ row.channel }}</td><td>{{ row.message_type }}</td>
            <td>{{ row.mmsi }}</td><td>{{ row.status }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>`,
};
