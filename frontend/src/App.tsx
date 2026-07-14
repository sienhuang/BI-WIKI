import { Navigate, Route, Routes } from "react-router-dom"
import Layout from "./components/Layout"
import Projects from "./pages/Projects"
import Wiki from "./pages/Wiki"
import Sources from "./pages/Sources"
import Jobs from "./pages/Jobs"
import Search from "./pages/Search"
import Graph from "./pages/Graph"
import Lineage from "./pages/Lineage"
import Reviews from "./pages/Reviews"
import Eval from "./pages/Eval"
import Pipeline from "./pages/Pipeline"
import MyProfile from "./pages/MyProfile"
import Analyze from "./pages/Analyze"

export default function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Navigate to="/wiki" replace />} />
        <Route path="/projects" element={<Projects />} />
        <Route path="/wiki" element={<Wiki />} />
        <Route path="/sources" element={<Sources />} />
        <Route path="/search" element={<Search />} />
        <Route path="/graph" element={<Graph />} />
        <Route path="/lineage" element={<Lineage />} />
        <Route path="/reviews" element={<Reviews />} />
        <Route path="/eval" element={<Eval />} />
        <Route path="/pipeline" element={<Pipeline />} />
        <Route path="/analyze" element={<Analyze />} />
        <Route path="/profile" element={<MyProfile />} />
        <Route path="/jobs" element={<Jobs />} />
      </Routes>
    </Layout>
  )
}
