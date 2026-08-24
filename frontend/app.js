const { useState, useEffect } = React;

const API_BASE = "/api";

function App() {
  // Navigation & Mode state
  const [mode, setMode] = useState("CUSTOMER"); // "CUSTOMER" | "MERCHANT"
  const [activeTab, setActiveTab] = useState("landing");
  
  // Demo / Goal State
  const [goalText, setGoalText] = useState("I am a student and want to build a basic AI/ML workstation under ₹80,000.");
  const [isProcessing, setIsProcessing] = useState(false);
  const [decisionTrace, setDecisionTrace] = useState(null);
  
  // Cart & Approval Modal State
  const [cart, setCart] = useState([]);
  const [showApprovalModal, setShowApprovalModal] = useState(false);
  const [pendingActionItem, setPendingActionItem] = useState(null);
  
  // Smart Offer Modal State
  const [showNegotiatorModal, setShowNegotiatorModal] = useState(false);
  const [selectedProductForNegotiate, setSelectedProductForNegotiate] = useState(null);
  const [negotiationResult, setNegotiationResult] = useState(null);
  const [userOfferMessage, setUserOfferMessage] = useState("Can you give me a better price?");

  // Merchant Data State
  const [merchantMetrics, setMerchantMetrics] = useState(null);
  const [growthOpps, setGrowthOpps] = useState([]);
  const [readinessProducts, setReadinessProducts] = useState([]);

  // Auto-initialize lucide icons on render
  useEffect(() => {
    if (window.lucide) {
      window.lucide.createIcons();
    }
  });

  // Fetch Merchant Dashboard data
  const fetchMerchantData = async () => {
    try {
      const res = await fetch(`${API_BASE}/merchant/dashboard`);
      const data = await res.json();
      setMerchantMetrics(data);

      const oppRes = await fetch(`${API_BASE}/merchant/opportunities`);
      const oppData = await oppRes.json();
      setGrowthOpps(oppData);

      const readRes = await fetch(`${API_BASE}/merchant/readiness`);
      const readData = await readRes.json();
      setReadinessProducts(readData);
    } catch (e) {
      console.error("Failed to load merchant data", e);
    }
  };

  useEffect(() => {
    fetchMerchantData();
  }, []);

  // Execute Goal Analysis (Agent Pipeline)
  const handleAnalyzeGoal = async (customGoal) => {
    const textToRun = customGoal || goalText;
    setIsProcessing(true);
    setDecisionTrace(null);

    try {
      const res = await fetch(`${API_BASE}/shopping/analyze-goal`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          goal_text: textToRun,
          customer_id: "cust-demo-101",
          session_id: `sess-${Date.now()}`
        })
      });
      const data = await res.json();
      setDecisionTrace(data);
      if (activeTab === "landing") {
        setActiveTab("shopping");
      }
    } catch (e) {
      alert("Error calling GrowthX Agent Pipeline: " + e.message);
    } finally {
      setIsProcessing(false);
    }
  };

  // Run One-Click End-to-End Demo
  const handleRunDemo = async () => {
    setGoalText("I am a student and want to build a basic AI/ML workstation under ₹80,000.");
    setIsProcessing(true);
    try {
      const res = await fetch(`${API_BASE}/demo/run`, { method: "POST" });
      const data = await res.json();
      setDecisionTrace(data);
      setActiveTab("trace");
    } catch (e) {
      console.error(e);
    } finally {
      setIsProcessing(false);
    }
  };

  // Open Approval Modal
  const requestApproval = (item, type = "BUNDLE") => {
    setPendingActionItem({ item, type });
    setShowApprovalModal(true);
  };

  // Confirm Approval
  const confirmApproval = () => {
    if (pendingActionItem) {
      setCart((prev) => [...prev, pendingActionItem.item]);
      // Update Merchant metric simulation
      if (merchantMetrics) {
        setMerchantMetrics((prev) => ({
          ...prev,
          ai_assisted_conversions: prev.ai_assisted_conversions + 1
        }));
      }
    }
    setShowApprovalModal(false);
    setPendingActionItem(null);
    alert("✅ AI Action Approved! Item added to your active cart & recorded in Merchant Growth Analytics.");
  };

  // Open Smart Offer Negotiator
  const openNegotiator = (product) => {
    setSelectedProductForNegotiate(product);
    setNegotiationResult(null);
    setShowNegotiatorModal(true);
  };

  // Submit Negotiator Offer
  const handleNegotiateSubmit = async () => {
    if (!selectedProductForNegotiate) return;
    try {
      const res = await fetch(`${API_BASE}/shopping/negotiate-offer`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          product_id: selectedProductForNegotiate.id,
          customer_budget: decisionTrace?.intent?.budget || 80000.0,
          user_message: userOfferMessage
        })
      });
      const data = await res.json();
      setNegotiationResult(data);
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="flex h-screen overflow-hidden bg-[#0b0f19] text-gray-100">
      
      <!-- SIDEBAR -->
      <aside className="w-64 flex-shrink-0 bg-[#0f172a] border-r border-gray-800 flex flex-col justify-between">
        <div>
          <!-- BRAND HEADER -->
          <div className="p-5 border-b border-gray-800 flex items-center justify-between">
            <div className="flex items-center space-x-3 cursor-pointer" onClick={() => setActiveTab("landing")}>
              <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-indigo-600 to-violet-500 flex items-center justify-center font-bold text-white shadow-lg glow-indigo">
                GX
              </div>
              <div>
                <h1 className="text-xl font-extrabold tracking-tight text-white flex items-center gap-1">
                  Growth<span className="text-indigo-400">X</span>
                </h1>
                <p className="text-[10px] text-gray-400 uppercase tracking-widest font-semibold">Agentic Commerce</p>
              </div>
            </div>
            <span className="px-2 py-0.5 text-[10px] font-bold rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
              DEMO
            </span>
          </div>

          <!-- SIDEBAR NAV LINKS -->
          <nav className="p-4 space-y-6 text-sm font-medium">
            <!-- CORE -->
            <div>
              <p className="px-3 text-[11px] font-semibold text-gray-500 uppercase tracking-wider mb-2">Platform</p>
              <div className="space-y-1">
                <button
                  onClick={() => setActiveTab("landing")}
                  className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'landing' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                >
                  <i data-lucide="sparkles" className="w-4 h-4 mr-3"></i>
                  Overview & Landing
                </button>
              </div>
            </div>

            <!-- CUSTOMER MODE NAV -->
            {mode === "CUSTOMER" && (
              <div>
                <p className="px-3 text-[11px] font-semibold text-indigo-400 uppercase tracking-wider mb-2 flex items-center justify-between">
                  <span>Customer View</span>
                  <span className="w-2 h-2 rounded-full bg-indigo-400 animate-pulse"></span>
                </p>
                <div className="space-y-1">
                  <button
                    onClick={() => setActiveTab("shopping")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'shopping' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="bot" className="w-4 h-4 mr-3 text-indigo-400"></i>
                    AI Shopping Agent
                  </button>
                  <button
                    onClick={() => setActiveTab("recommendations")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'recommendations' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="sliders" className="w-4 h-4 mr-3"></i>
                    My Recommendations
                  </button>
                  <button
                    onClick={() => setActiveTab("bundles")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'bundles' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="package" className="w-4 h-4 mr-3"></i>
                    My Bundles
                  </button>
                  <button
                    onClick={() => setActiveTab("offers")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'offers' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="tag" className="w-4 h-4 mr-3"></i>
                    Smart Offers
                  </button>
                </div>
              </div>
            )}

            <!-- MERCHANT MODE NAV -->
            {mode === "MERCHANT" && (
              <div>
                <p className="px-3 text-[11px] font-semibold text-emerald-400 uppercase tracking-wider mb-2 flex items-center justify-between">
                  <span>Merchant View</span>
                  <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                </p>
                <div className="space-y-1">
                  <button
                    onClick={() => setActiveTab("merchant")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'merchant' ? 'bg-emerald-600/15 text-emerald-400 font-semibold border border-emerald-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="layout-dashboard" className="w-4 h-4 mr-3 text-emerald-400"></i>
                    Growth Dashboard
                  </button>
                  <button
                    onClick={() => setActiveTab("readiness")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'readiness' ? 'bg-emerald-600/15 text-emerald-400 font-semibold border border-emerald-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="check-circle" className="w-4 h-4 mr-3"></i>
                    AI Product Readiness
                  </button>
                  <button
                    onClick={() => setActiveTab("opportunities")}
                    className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'opportunities' ? 'bg-emerald-600/15 text-emerald-400 font-semibold border border-emerald-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                  >
                    <i data-lucide="trending-up" className="w-4 h-4 mr-3"></i>
                    Growth Opportunities
                  </button>
                </div>
              </div>
            )}

            <!-- AI SYSTEM NAV -->
            <div>
              <p className="px-3 text-[11px] font-semibold text-gray-500 uppercase tracking-wider mb-2">AI Intelligence</p>
              <div className="space-y-1">
                <button
                  onClick={() => setActiveTab("control_center")}
                  className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'control_center' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                >
                  <i data-lucide="cpu" className="w-4 h-4 mr-3 text-indigo-400"></i>
                  Agent Control Center
                </button>
                <button
                  onClick={() => setActiveTab("trace")}
                  className={`w-full flex items-center px-3 py-2.5 rounded-lg text-left transition-all ${activeTab === 'trace' ? 'bg-indigo-600/15 text-indigo-400 font-semibold border border-indigo-500/20' : 'text-gray-400 hover:text-gray-200 hover:bg-gray-800/50'}`}
                >
                  <i data-lucide="git-merge" className="w-4 h-4 mr-3 text-purple-400"></i>
                  Decision Trace
                </button>
              </div>
            </div>
          </nav>
        </div>

        <!-- ONE-CLICK DEMO BUTTON -->
        <div className="p-4 border-t border-gray-800">
          <button
            onClick={handleRunDemo}
            className="w-full py-2.5 px-3 rounded-xl bg-gradient-to-r from-indigo-600 via-purple-600 to-indigo-600 hover:opacity-95 text-white font-bold text-xs shadow-lg glow-indigo flex items-center justify-center gap-2 transition-all active:scale-95"
          >
            <i data-lucide="play" className="w-3.5 h-3.5 fill-current"></i>
            🚀 Run GrowthX Demo
          </button>
        </div>
      </aside>

      <!-- MAIN CONTENT WRAPPER -->
      <div className="flex-1 flex flex-col min-w-0 overflow-hidden">
        
        <!-- HEADER / MODE SWITCHER -->
        <header className="h-16 bg-[#0f172a]/80 backdrop-blur-md border-b border-gray-800 px-6 flex items-center justify-between z-10">
          <div className="flex items-center gap-3">
            <span className="text-sm font-semibold text-gray-400">Active Mode:</span>
            
            <!-- MODE SWITCH PILL -->
            <div className="p-1 bg-gray-900 border border-gray-800 rounded-xl flex items-center gap-1">
              <button
                onClick={() => { setMode("CUSTOMER"); setActiveTab("shopping"); }}
                className={`px-4 py-1.5 rounded-lg text-xs font-bold transition-all flex items-center gap-1.5 ${mode === 'CUSTOMER' ? 'bg-indigo-600 text-white shadow-md' : 'text-gray-400 hover:text-gray-200'}`}
              >
                <i data-lucide="shopping-bag" className="w-3.5 h-3.5"></i>
                CUSTOMER MODE
              </button>
              <button
                onClick={() => { setMode("MERCHANT"); setActiveTab("merchant"); }}
                className={`px-4 py-1.5 rounded-lg text-xs font-bold transition-all flex items-center gap-1.5 ${mode === 'MERCHANT' ? 'bg-emerald-600 text-white shadow-md' : 'text-gray-400 hover:text-gray-200'}`}
              >
                <i data-lucide="bar-chart-3" className="w-3.5 h-3.5"></i>
                MERCHANT MODE
              </button>
            </div>
          </div>

          <!-- TOP RIGHT ACTIONS -->
          <div className="flex items-center space-x-4">
            <div className="px-3 py-1 rounded-full bg-gray-900 border border-gray-800 text-xs text-gray-300 flex items-center gap-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
              <span>DEMO AI MODE</span>
            </div>

            <!-- CART INDICATOR -->
            <button
              onClick={() => setActiveTab("bundles")}
              className="relative p-2 rounded-lg bg-gray-900 border border-gray-800 text-gray-300 hover:text-white transition-all"
            >
              <i data-lucide="shopping-cart" className="w-4 h-4"></i>
              {cart.length > 0 && (
                <span className="absolute -top-1 -right-1 w-4 h-4 bg-indigo-500 text-white text-[10px] font-extrabold rounded-full flex items-center justify-center">
                  {cart.length}
                </span>
              )}
            </button>
          </div>
        </header>

        <!-- MAIN VIEW BODY -->
        <main className="flex-1 overflow-y-auto p-6 space-y-8">
          
          {/* LANDING PAGE */}
          {activeTab === "landing" && (
            <div className="max-w-5xl mx-auto space-y-12 py-6">
              
              <!-- HERO -->
              <div className="text-center space-y-6">
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-400 text-xs font-semibold">
                  <i data-lucide="zap" className="w-3.5 h-3.5"></i>
                  Next-Gen Agentic Commerce Engine
                </div>
                <h1 className="text-5xl font-extrabold text-white tracking-tight leading-tight">
                  From Customer Intent to <br/>
                  <span className="bg-clip-text text-transparent bg-gradient-to-r from-indigo-400 via-purple-400 to-pink-400">
                    Intelligent Commerce
                  </span>
                </h1>
                <p className="text-lg text-gray-400 max-w-2xl mx-auto leading-relaxed">
                  "An AI agent that doesn't just recommend. It decides, optimizes and acts."
                </p>
                <div className="flex items-center justify-center gap-4 pt-2">
                  <button
                    onClick={() => { setMode("CUSTOMER"); setActiveTab("shopping"); }}
                    className="px-6 py-3 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-sm shadow-lg glow-indigo flex items-center gap-2 transition-all"
                  >
                    <i data-lucide="bot" className="w-4 h-4"></i>
                    Try AI Shopping Agent
                  </button>
                  <button
                    onClick={() => { setMode("MERCHANT"); setActiveTab("merchant"); }}
                    className="px-6 py-3 rounded-xl bg-gray-800 hover:bg-gray-700 text-gray-200 font-bold text-sm border border-gray-700 flex items-center gap-2 transition-all"
                  >
                    <i data-lucide="line-chart" className="w-4 h-4"></i>
                    Open Merchant Dashboard
                  </button>
                </div>
              </div>

              <!-- AI AGENT PIPELINE FLOWCHART -->
              <div className="p-8 rounded-2xl glass-panel border border-gray-800 space-y-6">
                <div className="flex items-center justify-between border-b border-gray-800 pb-4">
                  <h3 className="text-lg font-bold text-white flex items-center gap-2">
                    <i data-lucide="git-branch" className="w-5 h-5 text-indigo-400"></i>
                    GrowthX Multi-Agent Autonomous Pipeline
                  </h3>
                  <span className="text-xs text-gray-400">Autonomous Decision Architecture</span>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-7 gap-3 text-center">
                  {[
                    { step: "1", title: "Customer Goal", desc: "Natural Language", color: "border-indigo-500/40 text-indigo-300" },
                    { step: "2", title: "Intent Extract", desc: "Budget & Priority", color: "border-purple-500/40 text-purple-300" },
                    { step: "3", title: "Product Discovery", desc: "Specs & Stock", color: "border-blue-500/40 text-blue-300" },
                    { step: "4", title: "Purchase Predict", desc: "ML Probability", color: "border-emerald-500/40 text-emerald-300" },
                    { step: "5", title: "Return Risk", desc: "ML Risk Guard", color: "border-yellow-500/40 text-yellow-300" },
                    { step: "6", title: "Growth Opt", desc: "Dynamic Bundles", color: "border-pink-500/40 text-pink-300" },
                    { step: "7", title: "Human Action", desc: "Approval & Growth", color: "border-teal-500/40 text-teal-300" },
                  ].map((node, idx) => (
                    <div key={idx} className={`p-3 rounded-xl bg-gray-900/60 border ${node.color} flex flex-col justify-between`}>
                      <span className="text-[10px] font-bold text-gray-500 uppercase">Step {node.step}</span>
                      <p className="text-xs font-extrabold mt-1">{node.title}</p>
                      <p className="text-[10px] text-gray-400 mt-1">{node.desc}</p>
                    </div>
                  ))}
                </div>
              </div>

              <!-- KEY HIGHLIGHTS GRID -->
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="p-6 rounded-2xl bg-gray-900/50 border border-gray-800 space-y-3">
                  <div className="w-10 h-10 rounded-xl bg-indigo-500/10 text-indigo-400 flex items-center justify-center font-bold">
                    <i data-lucide="target" className="w-5 h-5"></i>
                  </div>
                  <h4 className="text-base font-bold text-white">Goal-Based Commerce</h4>
                  <p className="text-xs text-gray-400 leading-relaxed">
                    Customers shop by expressing intent ("build an AI workstation under ₹80k") rather than filtering rigid catalog names.
                  </p>
                </div>
                <div className="p-6 rounded-2xl bg-gray-900/50 border border-gray-800 space-y-3">
                  <div className="w-10 h-10 rounded-xl bg-purple-500/10 text-purple-400 flex items-center justify-center font-bold">
                    <i data-lucide="cpu" className="w-5 h-5"></i>
                  </div>
                  <h4 className="text-base font-bold text-white">Scikit-Learn ML Engines</h4>
                  <p className="text-xs text-gray-400 leading-relaxed">
                    Predicts purchase probability and return risk in real-time to optimize margin and prevent post-purchase regret.
                  </p>
                </div>
                <div className="p-6 rounded-2xl bg-gray-900/50 border border-gray-800 space-y-3">
                  <div className="w-10 h-10 rounded-xl bg-emerald-500/10 text-emerald-400 flex items-center justify-center font-bold">
                    <i data-lucide="shield-check" className="w-5 h-5"></i>
                  </div>
                  <h4 className="text-base font-bold text-white">Human Approval Guardrail</h4>
                  <p className="text-xs text-gray-400 leading-relaxed">
                    Responsible Agentic AI: Important commerce decisions requiring discounts or cart additions always request explicit user confirmation.
                  </p>
                </div>
              </div>
            </div>
          )}

          {/* AI SHOPPING AGENT EXPERIENCE */}
          {activeTab === "shopping" && (
            <div className="max-w-5xl mx-auto space-y-6">
              
              <!-- GOAL INPUT CARD -->
              <div className="p-6 rounded-2xl glass-panel border border-gray-800 space-y-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-lg font-bold text-white flex items-center gap-2">
                    <i data-lucide="message-square" className="w-5 h-5 text-indigo-400"></i>
                    Describe Your Goal to GrowthX AI
                  </h2>
                  <button
                    onClick={() => handleAnalyzeGoal("I am a student and want to build a basic AI/ML workstation under ₹80,000.")}
                    className="text-xs text-indigo-400 hover:text-indigo-300 font-semibold underline"
                  >
                    Load Sample Goal (Student ML Workstation)
                  </button>
                </div>

                <div className="flex gap-3">
                  <input
                    type="text"
                    value={goalText}
                    onChange={(e) => setGoalText(e.target.value)}
                    placeholder="e.g., I am a student and want to build an AI/ML workstation under ₹80,000..."
                    className="flex-1 px-4 py-3 bg-gray-900 border border-gray-700 rounded-xl text-sm text-white focus:outline-none focus:border-indigo-500"
                  />
                  <button
                    onClick={() => handleAnalyzeGoal()}
                    disabled={isProcessing}
                    className="px-6 py-3 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-sm shadow-md flex items-center gap-2 disabled:opacity-50"
                  >
                    {isProcessing ? (
                      <span className="flex items-center gap-2">
                        <i data-lucide="loader-2" className="w-4 h-4 animate-spin"></i>
                        Agent Reasoning...
                      </span>
                    ) : (
                      <>
                        <i data-lucide="send" className="w-4 h-4"></i>
                        Run AI Agent
                      </>
                    )}
                  </button>
                </div>

                <!-- EDITABLE INTENT CHIPS -->
                {decisionTrace?.intent && (
                  <div className="pt-3 border-t border-gray-800/60 space-y-2">
                    <p className="text-xs font-semibold text-gray-400">Extracted Goal Intent Chips:</p>
                    <div className="flex flex-wrap gap-2">
                      <div className="px-3 py-1 rounded-lg bg-indigo-500/10 border border-indigo-500/20 text-indigo-300 text-xs font-bold flex items-center gap-1.5">
                        <span>Goal:</span> <span className="text-white">{decisionTrace.intent.goal}</span>
                      </div>
                      <div className="px-3 py-1 rounded-lg bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-xs font-bold flex items-center gap-1.5">
                        <span>Budget:</span> <span className="text-white">{decisionTrace.intent.budget_formatted}</span>
                      </div>
                      <div className="px-3 py-1 rounded-lg bg-purple-500/10 border border-purple-500/20 text-purple-300 text-xs font-bold flex items-center gap-1.5">
                        <span>Priority:</span> <span className="text-white">{decisionTrace.intent.priority}</span>
                      </div>
                      <div className="px-3 py-1 rounded-lg bg-yellow-500/10 border border-yellow-500/20 text-yellow-300 text-xs font-bold flex items-center gap-1.5">
                        <span>User Type:</span> <span className="text-white">{decisionTrace.intent.user_type}</span>
                      </div>
                    </div>
                  </div>
                )}
              </div>

              <!-- LIVE AGENT ACTIVITY STEP TICKER -->
              {decisionTrace?.agent_logs && (
                <div className="p-5 rounded-2xl bg-gray-900/80 border border-gray-800 space-y-3">
                  <div className="flex items-center justify-between text-xs text-gray-400">
                    <span className="font-bold text-gray-300 flex items-center gap-2">
                      <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
                      Autonomous Agent Execution Terminal
                    </span>
                    <span>6 Agents Coordinated</span>
                  </div>

                  <div className="space-y-2 max-h-48 overflow-y-auto pr-2">
                    {decisionTrace.agent_logs.map((log, idx) => (
                      <div key={idx} className="flex items-start text-xs space-x-3 bg-gray-950/60 p-2.5 rounded-lg border border-gray-800/50">
                        <span className="text-emerald-400 font-bold">✓</span>
                        <span className="text-gray-500 font-mono text-[11px]">{log.timestamp}</span>
                        <span className="text-indigo-400 font-bold">{log.agent_name}:</span>
                        <span className="text-gray-200">{log.message}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              <!-- TOP RECOMMENDATION CARD WITH COMPOSITE SCORE -->
              {decisionTrace?.top_recommendation && (
                <div className="p-6 rounded-2xl bg-gradient-to-br from-gray-900 to-indigo-950/40 border border-indigo-500/30 space-y-6">
                  
                  <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-gray-800 pb-4">
                    <div>
                      <div className="flex items-center gap-2">
                        <span className="px-2.5 py-0.5 rounded-md bg-indigo-600 text-white text-[10px] font-extrabold uppercase">
                          TOP AI MATCH
                        </span>
                        <span className="text-xs text-gray-400">Rank #1 Candidate</span>
                      </div>
                      <h3 className="text-2xl font-extrabold text-white mt-1">
                        {decisionTrace.top_recommendation.product.name}
                      </h3>
                      <p className="text-xs text-gray-400 mt-1">
                        {decisionTrace.top_recommendation.product.category} • {decisionTrace.top_recommendation.product.brand}
                      </p>
                    </div>

                    <!-- AI MATCH SCORE BADGE -->
                    <div className="p-4 rounded-xl bg-gray-900/90 border border-indigo-500/40 text-center glow-indigo min-w-[140px]">
                      <p className="text-[10px] font-bold text-gray-400 uppercase">AI Match Score</p>
                      <p className="text-3xl font-extrabold text-indigo-400">
                        {decisionTrace.top_recommendation.ai_match_score}<span className="text-sm font-normal text-gray-400">/100</span>
                      </p>
                    </div>
                  </div>

                  <!-- METRICS BREAKDOWN GRID -->
                  <div className="grid grid-cols-2 md:grid-cols-5 gap-3 text-center">
                    <div className="p-3 rounded-xl bg-gray-900/60 border border-gray-800">
                      <p className="text-[10px] text-gray-400">Budget Match</p>
                      <p className="text-base font-bold text-emerald-400">{decisionTrace.top_recommendation.budget_match_pct}%</p>
                    </div>
                    <div className="p-3 rounded-xl bg-gray-900/60 border border-gray-800">
                      <p className="text-[10px] text-gray-400">Feature Match</p>
                      <p className="text-base font-bold text-indigo-400">{decisionTrace.top_recommendation.feature_match_pct}%</p>
                    </div>
                    <div className="p-3 rounded-xl bg-gray-900/60 border border-gray-800">
                      <p className="text-[10px] text-gray-400">Goal Match</p>
                      <p className="text-base font-bold text-purple-400">{decisionTrace.top_recommendation.goal_match_pct}%</p>
                    </div>
                    <div className="p-3 rounded-xl bg-gray-900/60 border border-gray-800">
                      <p className="text-[10px] text-gray-400">Purchase Likelihood</p>
                      <p className="text-base font-bold text-emerald-400">{decisionTrace.predictions.purchase_probability_pct}%</p>
                    </div>
                    <div className="p-3 rounded-xl bg-gray-900/60 border border-gray-800">
                      <p className="text-[10px] text-gray-400">Return Risk</p>
                      <p className="text-base font-bold text-yellow-400">{decisionTrace.predictions.return_risk_pct}%</p>
                    </div>
                  </div>

                  <!-- BUNDLE PROPOSAL -->
                  {decisionTrace.bundle && (
                    <div className="p-5 rounded-xl bg-indigo-950/40 border border-indigo-500/20 space-y-3">
                      <div className="flex items-center justify-between">
                        <span className="text-xs font-bold text-indigo-300 uppercase tracking-wider flex items-center gap-1.5">
                          <i data-lucide="package" className="w-4 h-4"></i>
                          {decisionTrace.bundle.bundle_name}
                        </span>
                        <span className="text-xs text-emerald-400 font-bold">Save ₹{decisionTrace.bundle.savings.toLocaleString()}</span>
                      </div>

                      <p className="text-xs text-gray-300 leading-relaxed">{decisionTrace.bundle.explanation}</p>

                      <div className="flex items-center justify-between pt-2 border-t border-indigo-900/40">
                        <div>
                          <span className="text-xs text-gray-500 line-through mr-2">₹{decisionTrace.bundle.original_total.toLocaleString()}</span>
                          <span className="text-lg font-extrabold text-white">₹{decisionTrace.bundle.ai_optimized_total.toLocaleString()}</span>
                        </div>
                        <button
                          onClick={() => requestApproval(decisionTrace.bundle, "BUNDLE")}
                          className="px-5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs shadow-md flex items-center gap-2"
                        >
                          <i data-lucide="shopping-bag" className="w-4 h-4"></i>
                          Add AI Bundle to Cart
                        </button>
                      </div>
                    </div>
                  )}

                  <!-- EXPLAINABLE AI CARD -->
                  {decisionTrace.trust_explanation && (
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs pt-2">
                      <div className="p-4 rounded-xl bg-gray-900/70 border border-gray-800 space-y-2">
                        <p className="font-bold text-indigo-300">Why GrowthX Recommended This Product?</p>
                        <ul className="space-y-1 text-gray-300">
                          {decisionTrace.trust_explanation.why_product.map((r, i) => (
                            <li key={i} className="flex items-center gap-1.5">
                              <span className="text-emerald-400 font-bold">✓</span> {r}
                            </li>
                          ))}
                        </ul>
                      </div>

                      <div className="p-4 rounded-xl bg-gray-900/70 border border-gray-800 space-y-2">
                        <p className="font-bold text-purple-300">Why GrowthX Chose This Action?</p>
                        <ul className="space-y-1 text-gray-300">
                          {decisionTrace.trust_explanation.why_action.map((r, i) => (
                            <li key={i} className="flex items-center gap-1.5">
                              <span className="text-indigo-400 font-bold">✓</span> {r}
                            </li>
                          ))}
                        </ul>
                      </div>
                    </div>
                  )}

                </div>
              )}
            </div>
          )}

          {/* MY RECOMMENDATIONS & PRODUCT CATALOG */}
          {activeTab === "recommendations" && (
            <div className="max-w-5xl mx-auto space-y-6">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <i data-lucide="sliders" className="w-5 h-5 text-indigo-400"></i>
                AI Product Recommendations Catalog
              </h2>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {readinessProducts.map((p) => (
                  <div key={p.id} className="p-6 rounded-2xl glass-panel border border-gray-800 space-y-4">
                    <div className="flex justify-between items-start">
                      <div>
                        <span className="text-[10px] font-bold text-indigo-400 uppercase tracking-widest">{p.category}</span>
                        <h3 className="text-lg font-bold text-white">{p.name}</h3>
                        <p className="text-xs text-gray-400">Rating {p.rating} ⭐ ({p.reviews} reviews)</p>
                      </div>
                      <span className="px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-400 text-xs font-bold">
                        ₹{p.price.toLocaleString()}
                      </span>
                    </div>

                    <div className="text-xs text-gray-300 space-y-1">
                      <p><strong className="text-gray-400">Key Features:</strong> {p.features.join(", ")}</p>
                      <p><strong className="text-gray-400">Return Rate:</strong> {(p.return_rate * 100).toFixed(1)}%</p>
                    </div>

                    <div className="flex gap-2 pt-2 border-t border-gray-800">
                      <button
                        onClick={() => openNegotiator(p)}
                        className="flex-1 py-2 rounded-xl bg-gray-800 hover:bg-gray-700 text-indigo-300 font-bold text-xs border border-gray-700 flex items-center justify-center gap-1.5"
                      >
                        <i data-lucide="message-square" className="w-3.5 h-3.5"></i>
                        Negotiate Smart Offer
                      </button>
                      <button
                        onClick={() => requestApproval(p, "PRODUCT")}
                        className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-xs flex items-center justify-center gap-1"
                      >
                        <i data-lucide="shopping-cart" className="w-3.5 h-3.5"></i>
                        Add to Cart
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* MY BUNDLES PAGE */}
          {activeTab === "bundles" && (
            <div className="max-w-5xl mx-auto space-y-6">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <i data-lucide="package" className="w-5 h-5 text-indigo-400"></i>
                AI Dynamic Bundle Builder
              </h2>
              
              {decisionTrace?.bundle ? (
                <div className="p-6 rounded-2xl glass-panel border border-indigo-500/30 space-y-6">
                  <div className="flex justify-between items-center border-b border-gray-800 pb-4">
                    <div>
                      <h3 className="text-xl font-extrabold text-white">{decisionTrace.bundle.bundle_name}</h3>
                      <p className="text-xs text-gray-400 mt-1">Goal Match: {decisionTrace.bundle.goal_match_pct}%</p>
                    </div>
                    <div className="text-right">
                      <p className="text-xs text-gray-400 line-through">₹{decisionTrace.bundle.original_total.toLocaleString()}</p>
                      <p className="text-2xl font-extrabold text-emerald-400">₹{decisionTrace.bundle.ai_optimized_total.toLocaleString()}</p>
                    </div>
                  </div>

                  <div className="space-y-3">
                    <p className="text-xs font-bold text-gray-400 uppercase">Included Bundle Items:</p>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                      {decisionTrace.bundle.items.map((item, idx) => (
                        <div key={idx} className="p-3 rounded-xl bg-gray-900 border border-gray-800 flex justify-between items-center text-xs">
                          <span className="font-bold text-white">{item.name}</span>
                          <span className="text-gray-400">₹{item.price.toLocaleString()}</span>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div className="pt-4 border-t border-gray-800 flex justify-end">
                    <button
                      onClick={() => requestApproval(decisionTrace.bundle, "BUNDLE")}
                      className="px-6 py-3 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs shadow-lg flex items-center gap-2"
                    >
                      <i data-lucide="shopping-bag" className="w-4 h-4"></i>
                      Add AI Bundle to Cart (Save ₹{decisionTrace.bundle.savings.toLocaleString()})
                    </button>
                  </div>
                </div>
              ) : (
                <div className="p-12 text-center text-gray-400 bg-gray-900/40 rounded-2xl border border-gray-800">
                  <p>Run the AI Shopping Agent to generate an optimized dynamic bundle for your goal.</p>
                </div>
              )}
            </div>
          )}

          {/* MERCHANT DASHBOARD */}
          {activeTab === "merchant" && merchantMetrics && (
            <div className="max-w-6xl mx-auto space-y-8">
              
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-2xl font-extrabold text-white">GrowthX Merchant Intelligence</h2>
                  <p className="text-xs text-gray-400 mt-1">Autonomous Revenue Optimization & Conversion Analytics</p>
                </div>
                <span className="px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-400 text-xs font-bold border border-emerald-500/20">
                  LIVE ANALYTICS
                </span>
              </div>

              <!-- KEY METRICS CARDS GRID -->
              <div className="grid grid-cols-2 md:grid-cols-6 gap-4">
                <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 text-center space-y-1">
                  <p className="text-[10px] font-bold text-gray-400 uppercase">Total Revenue</p>
                  <p className="text-xl font-extrabold text-white">{merchantMetrics.total_revenue_formatted}</p>
                </div>
                <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 text-center space-y-1">
                  <p className="text-[10px] font-bold text-gray-400 uppercase">Conversion Rate</p>
                  <p className="text-xl font-extrabold text-emerald-400">{merchantMetrics.conversion_rate_pct}%</p>
                </div>
                <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 text-center space-y-1">
                  <p className="text-[10px] font-bold text-gray-400 uppercase">AI Conversions</p>
                  <p className="text-xl font-extrabold text-indigo-400">{merchantMetrics.ai_assisted_conversions}</p>
                </div>
                <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 text-center space-y-1">
                  <p className="text-[10px] font-bold text-gray-400 uppercase">Revenue Opp.</p>
                  <p className="text-xl font-extrabold text-purple-400">{merchantMetrics.revenue_opportunity_formatted}</p>
                </div>
                <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 text-center space-y-1">
                  <p className="text-[10px] font-bold text-gray-400 uppercase">Avg Order Value</p>
                  <p className="text-xl font-extrabold text-white">{merchantMetrics.average_order_value_formatted}</p>
                </div>
                <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 text-center space-y-1">
                  <p className="text-[10px] font-bold text-gray-400 uppercase">Return Risk</p>
                  <p className="text-xl font-extrabold text-yellow-400">{merchantMetrics.return_risk_pct}%</p>
                </div>
              </div>

              <!-- REVENUE TREND GRAPH & CATEGORY PERFORMANCE -->
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <!-- REVENUE TREND -->
                <div className="p-6 rounded-2xl glass-panel border border-gray-800 space-y-4">
                  <h3 className="text-sm font-bold text-white flex items-center gap-2">
                    <i data-lucide="trending-up" className="w-4 h-4 text-emerald-400"></i>
                    7-Day AI-Driven Revenue Trend
                  </h3>
                  
                  <div className="h-48 flex items-end justify-between gap-3 pt-6 px-2 border-b border-gray-800 pb-2">
                    {merchantMetrics.revenue_trend.map((item, idx) => (
                      <div key={idx} className="flex-1 flex flex-col items-center gap-2">
                        <div className="w-full bg-indigo-600/30 hover:bg-indigo-500/50 rounded-t-md transition-all relative group" style={{ height: `${(item.revenue / 1500000) * 100}%` }}>
                          <span className="absolute -top-7 left-1/2 -translate-x-1/2 text-[9px] bg-gray-900 px-1.5 py-0.5 rounded text-gray-300 opacity-0 group-hover:opacity-100 transition-all">
                            ₹{(item.revenue/100000).toFixed(1)}L
                          </span>
                        </div>
                        <span className="text-[10px] text-gray-400 font-mono">{item.day}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <!-- CATEGORY PERFORMANCE -->
                <div className="p-6 rounded-2xl glass-panel border border-gray-800 space-y-4">
                  <h3 className="text-sm font-bold text-white flex items-center gap-2">
                    <i data-lucide="layers" className="w-4 h-4 text-indigo-400"></i>
                    Category Intelligence & Readiness
                  </h3>

                  <div className="space-y-3">
                    {merchantMetrics.category_performance.map((cat, idx) => (
                      <div key={idx} className="p-3 rounded-xl bg-gray-900/60 border border-gray-800 flex justify-between items-center text-xs">
                        <div>
                          <p className="font-bold text-white">{cat.category}</p>
                          <p className="text-[10px] text-gray-400">Return Rate: {cat.return_rate}</p>
                        </div>
                        <div className="text-right">
                          <span className="px-2.5 py-1 rounded-lg bg-indigo-500/10 text-indigo-300 font-bold">
                            Readiness: {cat.readiness}/100
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>

            </div>
          )}

          {/* AI PRODUCT READINESS PAGE */}
          {activeTab === "readiness" && (
            <div className="max-w-5xl mx-auto space-y-6">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <i data-lucide="check-circle" className="w-5 h-5 text-emerald-400"></i>
                AI Product Catalog Readiness Scores
              </h2>

              <div className="space-y-4">
                {readinessProducts.map((p) => (
                  <div key={p.id} className="p-5 rounded-2xl glass-panel border border-gray-800 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
                    <div className="space-y-1">
                      <div className="flex items-center gap-2">
                        <h3 className="text-base font-bold text-white">{p.name}</h3>
                        <span className="text-xs text-gray-400">({p.category})</span>
                      </div>
                      <p className="text-xs text-gray-400">Price: ₹{p.price.toLocaleString()} • Margin: {(p.margin * 100).toFixed(0)}%</p>
                    </div>

                    <div className="flex items-center gap-4">
                      <div className="text-right">
                        <span className="text-xs text-gray-400">AI Readiness Score</span>
                        <p className="text-xl font-extrabold text-emerald-400">{p.readiness_score}/100</p>
                      </div>
                      <button
                        onClick={() => alert(`Catalog Optimization Tip for ${p.name}: Add detailed battery life, thermal throttling metrics, and GPU VRAM benchmarks to raise score to 98/100.`)}
                        className="px-4 py-2 rounded-xl bg-gray-800 hover:bg-gray-700 text-xs font-bold text-indigo-300 border border-gray-700"
                      >
                        Optimize Catalog
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* GROWTH OPPORTUNITIES PAGE */}
          {activeTab === "opportunities" && (
            <div className="max-w-5xl mx-auto space-y-6">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <i data-lucide="trending-up" className="w-5 h-5 text-purple-400"></i>
                AI Revenue Growth Opportunities
              </h2>

              <div className="space-y-4">
                {growthOpps.map((opp) => (
                  <div key={opp.id} className="p-6 rounded-2xl glass-panel border border-gray-800 space-y-3">
                    <div className="flex justify-between items-center">
                      <span className="px-3 py-1 rounded-full bg-purple-500/10 text-purple-300 text-xs font-bold">
                        {opp.category}
                      </span>
                      <span className="text-lg font-extrabold text-emerald-400">Potential: {opp.potential_revenue_formatted}</span>
                    </div>

                    <h3 className="text-base font-bold text-white">{opp.title}</h3>
                    <p className="text-xs text-gray-300">{opp.description}</p>

                    <div className="p-3 rounded-xl bg-gray-900 border border-indigo-500/20 text-xs text-indigo-300 font-medium">
                      <strong>AI Recommendation:</strong> {opp.ai_recommendation}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* AGENT CONTROL CENTER */}
          {activeTab === "control_center" && (
            <div className="max-w-5xl mx-auto space-y-6">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <i data-lucide="cpu" className="w-5 h-5 text-indigo-400"></i>
                Multi-Agent Control Center
              </h2>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {[
                  { name: "Goal Agent", role: "Intent & Constraint Extraction", status: "Active", health: "100%" },
                  { name: "Product Agent", role: "Catalog Discovery & Specs Filter", status: "Active", health: "100%" },
                  { name: "Recommendation Agent", role: "Composite Scoring & Ranking", status: "Active", health: "99.8%" },
                  { name: "Prediction Agent", role: "Purchase & Return ML Inference", status: "Active", health: "100%" },
                  { name: "Growth Agent", role: "Revenue Optimization & Bundling", status: "Active", health: "99.5%" },
                  { name: "Trust Agent", role: "Explainability & Approval Layer", status: "Active", health: "100%" },
                ].map((agent, i) => (
                  <div key={i} className="p-5 rounded-2xl glass-panel border border-gray-800 space-y-2">
                    <div className="flex justify-between items-center">
                      <span className="font-bold text-white text-sm">{agent.name}</span>
                      <span className="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
                    </div>
                    <p className="text-xs text-gray-400">{agent.role}</p>
                    <div className="pt-2 border-t border-gray-800 flex justify-between text-[11px] text-gray-500">
                      <span>Status: <strong className="text-emerald-400">{agent.status}</strong></span>
                      <span>Health: <strong className="text-white">{agent.health}</strong></span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* DECISION TRACE PAGE */}
          {activeTab === "trace" && decisionTrace && (
            <div className="max-w-5xl mx-auto space-y-6">
              <h2 className="text-xl font-bold text-white flex items-center gap-2">
                <i data-lucide="git-merge" className="w-5 h-5 text-purple-400"></i>
                Agent Autonomous Decision Trace
              </h2>

              <div className="p-6 rounded-2xl glass-panel border border-gray-800 space-y-4">
                <div className="flex justify-between text-xs text-gray-400 border-b border-gray-800 pb-3">
                  <span>Session: <strong>{decisionTrace.session_id}</strong></span>
                  <span>Customer Goal: <strong>"{decisionTrace.customer_goal}"</strong></span>
                </div>

                <div className="space-y-3 pt-2">
                  <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 space-y-1">
                    <p className="text-xs font-bold text-indigo-400 uppercase">Step 1: Goal Intent</p>
                    <p className="text-xs text-gray-200">Extracted Goal: {decisionTrace.intent.goal} | Budget: {decisionTrace.intent.budget_formatted}</p>
                  </div>
                  <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 space-y-1">
                    <p className="text-xs font-bold text-purple-400 uppercase">Step 2: ML Inference</p>
                    <p className="text-xs text-gray-200">Purchase Probability: {decisionTrace.predictions.purchase_probability_pct}% | Return Risk: {decisionTrace.predictions.return_risk_pct}%</p>
                  </div>
                  <div className="p-4 rounded-xl bg-gray-900 border border-gray-800 space-y-1">
                    <p className="text-xs font-bold text-emerald-400 uppercase">Step 3: Growth Action Chosen</p>
                    <p className="text-xs text-gray-200">Action: {decisionTrace.growth_action} ({decisionTrace.bundle?.bundle_name})</p>
                  </div>
                </div>
              </div>
            </div>
          )}

        </main>
      </div>

      <!-- HUMAN APPROVAL MODAL -->
      {showApprovalModal && pendingActionItem && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="max-w-md w-full p-6 rounded-2xl bg-gray-900 border border-indigo-500/40 space-y-5 shadow-2xl glow-indigo">
            <div className="flex items-center space-x-3 text-indigo-400">
              <i data-lucide="shield-alert" className="w-6 h-6"></i>
              <h3 className="text-lg font-bold text-white">AI Wants Your Approval</h3>
            </div>

            <p className="text-xs text-gray-300 leading-relaxed">
              GrowthX Trust Agent has prepared an optimized AI action. Please review and confirm before adding to cart:
            </p>

            <div className="p-4 rounded-xl bg-gray-950 border border-gray-800 space-y-2 text-xs">
              <p className="font-bold text-white">
                {pendingActionItem.item.bundle_name || pendingActionItem.item.name}
              </p>
              {pendingActionItem.item.ai_optimized_total && (
                <p className="text-emerald-400 font-bold">
                  Total: ₹{pendingActionItem.item.ai_optimized_total.toLocaleString()} (Save ₹{pendingActionItem.item.savings.toLocaleString()})
                </p>
              )}
            </div>

            <div className="flex gap-3 pt-2">
              <button
                onClick={confirmApproval}
                className="flex-1 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs"
              >
                Approve & Add
              </button>
              <button
                onClick={() => setShowApprovalModal(false)}
                className="px-4 py-2.5 rounded-xl bg-gray-800 hover:bg-gray-700 text-gray-300 font-bold text-xs"
              >
                Reject
              </button>
            </div>
          </div>
        </div>
      )}

      <!-- SMART OFFER NEGOTIATOR MODAL -->
      {showNegotiatorModal && selectedProductForNegotiate && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="max-w-lg w-full p-6 rounded-2xl bg-gray-900 border border-purple-500/40 space-y-5 shadow-2xl">
            <div className="flex justify-between items-center border-b border-gray-800 pb-3">
              <h3 className="text-base font-bold text-white flex items-center gap-2">
                <i data-lucide="message-square" className="w-5 h-5 text-purple-400"></i>
                Smart Offer AI Negotiator
              </h3>
              <button onClick={() => setShowNegotiatorModal(false)} className="text-gray-400 hover:text-white">✕</button>
            </div>

            <div className="space-y-3 text-xs">
              <p className="text-gray-300">Product: <strong>{selectedProductForNegotiate.name}</strong> (Listed: ₹{selectedProductForNegotiate.price.toLocaleString()})</p>
              
              <div className="space-y-1">
                <label className="text-gray-400">Your Negotiation Request:</label>
                <input
                  type="text"
                  value={userOfferMessage}
                  onChange={(e) => setUserOfferMessage(e.target.value)}
                  className="w-full px-3 py-2 bg-gray-950 border border-gray-700 rounded-lg text-white"
                />
              </div>

              <button
                onClick={handleNegotiateSubmit}
                className="w-full py-2.5 rounded-xl bg-purple-600 hover:bg-purple-500 text-white font-bold text-xs shadow-md"
              >
                Request Smart Counter-Offer
              </button>

              {negotiationResult && (
                <div className="p-4 rounded-xl bg-purple-950/40 border border-purple-500/30 space-y-2 mt-3">
                  <p className="font-bold text-purple-300">AI Growth Agent Counter-Offer:</p>
                  <p className="text-sm font-extrabold text-emerald-400">
                    Offered Price: ₹{negotiationResult.offered_price.toLocaleString()}
                  </p>
                  {negotiationResult.free_accessory && (
                    <p className="text-gray-200">Includes Free Incentive: {negotiationResult.free_accessory}</p>
                  )}
                  <ul className="space-y-1 text-gray-400 pt-1 border-t border-purple-900/40">
                    {negotiationResult.explanation_reasons.map((r, i) => (
                      <li key={i}>• {r}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        </div>
      )}

    </div>
  );
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />);
