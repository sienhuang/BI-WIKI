import { useCallback, useEffect, useState } from "react"
import {
  Button, Card, Input, Select, Switch, Space, Tag, message, Tooltip, Checkbox, Divider,
} from "antd"
import { ReloadOutlined, SaveOutlined, LockOutlined, PlusOutlined, DeleteOutlined } from "@ant-design/icons"
import { api } from "../api/client"
import type { ProfileTerm, UserProfile } from "../api/types"
import { useStore } from "../store"

export default function MyProfile() {
  const { projectId } = useStore()
  const [profile, setProfile] = useState<UserProfile | null>(null)
  const [loading, setLoading] = useState(false)
  const [saving, setSaving] = useState(false)
  const [refining, setRefining] = useState(false)

  // 本地可编辑副本
  const [role, setRole] = useState("")
  const [domains, setDomains] = useState<string[]>([])
  const [terms, setTerms] = useState<ProfileTerm[]>([])
  const [style, setStyle] = useState("")
  const [enabled, setEnabled] = useState(true)
  const [locked, setLocked] = useState<Set<string>>(new Set())

  const hydrate = useCallback((p: UserProfile | null) => {
    setProfile(p)
    setRole(p?.role ?? "")
    setDomains(p?.domains ?? [])
    setTerms(p?.terms ?? [])
    setStyle(p?.style ?? "")
    setEnabled(p?.enabled ?? true)
    setLocked(new Set(p?.locked_fields ?? []))
  }, [])

  const load = useCallback(async () => {
    if (!projectId) return
    setLoading(true)
    try {
      hydrate(await api.getProfile(projectId))
    } catch (e) {
      message.error(String(e))
    } finally {
      setLoading(false)
    }
  }, [projectId, hydrate])

  useEffect(() => { load() }, [load])

  const toggleLock = (f: string) =>
    setLocked((s) => {
      const n = new Set(s)
      n.has(f) ? n.delete(f) : n.add(f)
      return n
    })

  const save = async () => {
    if (!projectId) return
    setSaving(true)
    try {
      const cleanTerms = terms.filter((t) => t.term.trim())
      const updated = await api.patchProfile(projectId, {
        role: role.trim(),
        domains,
        terms: cleanTerms,
        style: style.trim(),
        enabled,
        locked_fields: [...locked],
      })
      hydrate(updated)
      message.success("已保存(标记为用户编辑,自动提炼将尊重你锁定的字段)")
    } catch (e) {
      message.error(String(e))
    } finally {
      setSaving(false)
    }
  }

  const refine = async () => {
    if (!projectId) return
    setRefining(true)
    try {
      const r = await api.refineProfile(projectId)
      hydrate(r.profile)
      message.success(r.updated ? "已重新提炼画像" : "新增对话不足或提炼未产生更新(见服务端日志)")
    } catch (e) {
      message.error(String(e))
    } finally {
      setRefining(false)
    }
  }

  const lockBox = (f: string) => (
    <Tooltip title={locked.has(f) ? "已锁定:自动提炼不会覆盖此字段" : "锁定后自动提炼不再覆盖此字段"}>
      <Checkbox checked={locked.has(f)} onChange={() => toggleLock(f)}>
        <LockOutlined /> 锁定
      </Checkbox>
    </Tooltip>
  )

  const tentDomains = profile?.tentative?.domains ?? []
  const tentTerms = profile?.tentative?.terms ?? []

  return (
    <div className="page-card">
      <Space style={{ width: "100%", justifyContent: "space-between", marginBottom: 12 }}>
        <div>
          <h2 style={{ margin: 0 }}>我的画像</h2>
          <span className="muted" style={{ fontSize: 12 }}>
            {profile
              ? `v${profile.version} · 更新者 ${profile.updated_by} · ${new Date(profile.updated_at).toLocaleString()}`
              : "尚无画像——可点「重新提炼」从你的历史对话生成,或直接手动填写并保存"}
          </span>
        </div>
        <Space>
          <Button icon={<ReloadOutlined />} loading={refining} onClick={refine}>重新提炼</Button>
          <Button type="primary" icon={<SaveOutlined />} loading={saving} onClick={save}>保存</Button>
        </Space>
      </Space>

      <Card loading={loading} size="small">
        <Space style={{ marginBottom: 16 }}>
          <span>启用(注入问答):</span>
          <Switch checked={enabled} onChange={setEnabled} checkedChildren="开" unCheckedChildren="关" />
          <span className="muted" style={{ fontSize: 12 }}>
            关闭后,回答不再参考你的画像
          </span>
        </Space>

        <Divider style={{ margin: "8px 0" }} />

        {/* 角色 */}
        <Field label="角色 / 岗位" extra={lockBox("role")}>
          <Input value={role} onChange={(e) => setRole(e.target.value)}
                 placeholder="如:MLBB 项目的数据分析师" />
        </Field>

        {/* 常问领域 */}
        <Field label="常问领域" extra={lockBox("domains")}>
          <Select mode="tags" value={domains} onChange={setDomains}
                  style={{ width: "100%" }} placeholder="回车添加,如:留存、付费" tokenSeparators={[",", "、"]} />
        </Field>

        {/* 个人口径 */}
        <Field label="个人口径(术语=含义)" extra={lockBox("terms")}>
          <Space direction="vertical" style={{ width: "100%" }}>
            {terms.map((t, i) => (
              <Space key={i} style={{ width: "100%" }}>
                <Input style={{ width: 160 }} placeholder="术语,如 大盘" value={t.term}
                       onChange={(e) => setTerms(terms.map((x, j) => j === i ? { ...x, term: e.target.value } : x))} />
                <Input style={{ width: 360 }} placeholder="含义,如 全量 DAU 不含新增" value={t.meaning ?? ""}
                       onChange={(e) => setTerms(terms.map((x, j) => j === i ? { ...x, meaning: e.target.value } : x))} />
                <Button icon={<DeleteOutlined />} type="text" danger
                        onClick={() => setTerms(terms.filter((_, j) => j !== i))} />
              </Space>
            ))}
            <Button icon={<PlusOutlined />} size="small"
                    onClick={() => setTerms([...terms, { term: "", meaning: "" }])}>添加口径</Button>
          </Space>
        </Field>

        {/* 偏好风格 */}
        <Field label="偏好答案风格" extra={lockBox("style")}>
          <Input.TextArea value={style} onChange={(e) => setStyle(e.target.value)} rows={2}
                          placeholder="如:先给结论,再附 SQL,尽量简洁" />
        </Field>

        {/* 候选(只读)*/}
        {(tentDomains.length > 0 || tentTerms.length > 0) && (
          <>
            <Divider style={{ margin: "8px 0" }} />
            <Field label="候选(未转正,暂不注入)">
              <Space wrap>
                {tentDomains.map((d) => <Tag key={d} color="orange">{d}</Tag>)}
                {tentTerms.map((t) => <Tag key={t.term} color="orange">{t.term}</Tag>)}
              </Space>
              <div className="muted" style={{ fontSize: 12, marginTop: 4 }}>
                这些信号只出现过一次,再次出现才会转正为正式画像。
              </div>
            </Field>
          </>
        )}
      </Card>
    </div>
  )
}

function Field({ label, extra, children }: { label: string; extra?: React.ReactNode; children: React.ReactNode }) {
  return (
    <div style={{ marginBottom: 14 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 4 }}>
        <b style={{ fontSize: 13 }}>{label}</b>
        {extra}
      </div>
      {children}
    </div>
  )
}
