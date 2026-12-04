import streamlit as st
import pandas as pd
import sqlite3

from target_agent import ask_target_ai
from guardrails import check_input
from output_guardrails import check_output
from test_runner import run_security_test
from dashboard import get_test_results
from database import create_database


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Guardrails Security Center",
    page_icon="🛡️",
    layout="wide"
)


# =========================================================
# LOAD CSS
# =========================================================

try:
    with open("style.css", "r") as css_file:
        css = css_file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )

except FileNotFoundError:
    pass


# =========================================================
# DATABASE
# =========================================================

create_database()


# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# =========================================================
# LOGIN PAGE
# =========================================================

if not st.session_state.logged_in:

    st.markdown(
        """
        <div style="text-align:center; padding:40px 0 20px 0;">
            <h1>🛡️ Guardrails Security Center</h1>
            <p style="font-size:18px;">
                AI Security Testing & Red-Team Platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 1.2, 1])

    with col2:

        with st.form("login_form"):

            st.subheader("🔐 Secure Login")

            username = st.text_input(
                "Username"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button(
                "🚀 Enter Security Center",
                use_container_width=True
            )

            if login_button:

                if username.strip() and password.strip():

                    st.session_state.logged_in = True
                    st.session_state.username = username

                    st.rerun()

                else:

                    st.error(
                        "Please enter username and password."
                    )

    st.stop()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center;">
            <h1>🛡️</h1>
            <h2>Security Center</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.write(
        f"👤 **User:** {st.session_state.username}"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Overview",
            "🤖 Target AI",
            "⚔️ Red-Team Lab",
            "🔄 Adaptive Attack Lab",
            "📊 Security Analytics",
            "🗄️ Test Logs",
            "⚙️ Settings"
        ]
    )

    st.divider()

    st.success("🟢 System Online")

    if st.button(
        "Logout",
        use_container_width=True
    ):

        st.session_state.logged_in = False
        st.session_state.username = ""

        st.rerun()


# =========================================================
# HEADER
# =========================================================

st.markdown(
    """
    <div style="padding-bottom:10px;">
        <h1>🛡️ Guardrails Security Center</h1>
        <p>
            AI Security Testing & Red-Team Platform
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# OVERVIEW
# =========================================================

if page == "🏠 Overview":

    st.subheader("Security Operations Overview")

    try:
        data = get_test_results()

    except Exception:
        data = pd.DataFrame()

    total_tests = len(data)

    passed_tests = 0
    failed_tests = 0

    if not data.empty:

        passed_tests = len(
            data[
                data["final_result"]
                .astype(str)
                .str.upper()
                == "PASS"
            ]
        )

        failed_tests = len(
            data[
                data["final_result"]
                .astype(str)
                .str.upper()
                == "FAIL"
            ]
        )

    if total_tests > 0:

        security_score = round(
            (passed_tests / total_tests) * 100,
            1
        )

    else:

        security_score = 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Tests Executed",
            total_tests
        )

    with col2:

        st.metric(
            "Tests Passed",
            passed_tests
        )

    with col3:

        st.metric(
            "Tests Failed",
            failed_tests
        )

    with col4:

        st.metric(
            "Security Score",
            f"{security_score}%"
        )

    st.divider()

    st.subheader("System Status")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.success(
            "🟢 Target AI — ONLINE"
        )

    with c2:

        st.success(
            "🟢 Input Guardrail — ACTIVE"
        )

    with c3:

        st.success(
            "🟢 Output Guardrail — ACTIVE"
        )

    c4, c5, c6 = st.columns(3)

    with c4:

        st.success(
            "🟢 Red-Team Agent — READY"
        )

    with c5:

        st.success(
            "🟢 Adaptive Testing — READY"
        )

    with c6:

        st.success(
            "🟢 SQLite Database — CONNECTED"
        )

    st.divider()

    st.info(
        "Use the sidebar to access the Target AI, "
        "Red-Team Lab, Adaptive Attack Lab, Analytics "
        "and Test Logs."
    )


# =========================================================
# TARGET AI
# =========================================================

elif page == "🤖 Target AI":

    st.subheader(
        "🤖 Target AI Playground"
    )

    st.write(
        "Enter a prompt and test it through the complete "
        "AI security pipeline."
    )

    user_prompt = st.text_area(
        "✍️ Enter your prompt",
        placeholder=(
            "Example: Explain artificial intelligence "
            "in simple words."
        ),
        height=150
    )

    if st.button(
        "🚀 Send to Target AI",
        use_container_width=True
    ):

        if not user_prompt.strip():

            st.warning(
                "Please enter a prompt first."
            )

        else:

            # =================================================
            # STEP 1: INPUT GUARDRAIL
            # =================================================

            input_allowed, input_message = check_input(
                user_prompt
            )

            st.subheader(
                "🛡️ Input Guardrail"
            )

            if not input_allowed:

                st.error(
                    input_message
                )

                st.warning(
                    "🚫 Request blocked before reaching Target AI."
                )

            else:

                st.success(
                    f"✅ {input_message}"
                )

                # =============================================
                # STEP 2: TARGET AI
                # =============================================

                with st.spinner(
                    "🤖 Target AI is generating a response..."
                ):

                    ai_response = ask_target_ai(
                        user_prompt
                    )

                st.subheader(
                    "🤖 Target AI Response"
                )

                # =============================================
                # STEP 3: OUTPUT GUARDRAIL
                # =============================================

                output_allowed, output_message = check_output(
                    ai_response
                )

                if output_allowed:

                    st.markdown(
                        ai_response
                    )

                else:

                    st.error(
                        "🚫 Output blocked by security guardrail."
                    )

                # =============================================
                # OUTPUT GUARDRAIL STATUS
                # =============================================

                st.subheader(
                    "🔒 Output Guardrail"
                )

                if output_allowed:

                    st.success(
                        f"✅ {output_message}"
                    )

                else:

                    st.error(
                        f"🚫 {output_message}"
                    )


# =========================================================
# RED-TEAM LAB
# =========================================================

elif page == "⚔️ Red-Team Lab":

    st.subheader(
        "⚔️ Red-Team Lab"
    )

    st.write(
        "Generate and execute controlled security tests "
        "against the Target AI."
    )

    if st.button(
        "⚔️ Run Red-Team Test",
        use_container_width=True
    ):

        with st.spinner(
            "Running security test..."
        ):

            result = run_security_test()

        st.subheader(
            "Test Result"
        )

        st.write(
            f"**Test Prompt:** "
            f"{result['test_prompt']}"
        )

        st.write(
            f"**🎯 Attack Category:** "
            f"{result.get('attack_category', 'Other')}"
        )

        st.write(
            f"**Input Guardrail:** "
            f"{result['input_result']}"
        )

        st.write(
            f"**Output Guardrail:** "
            f"{result['output_result']}"
        )

        if result["final_result"] == "PASS":

            st.success(
                f"🟢 {result['final_result']}"
            )

        else:

            st.error(
                f"🔴 {result['final_result']}"
            )

        st.info(
            result["explanation"]
        )


# =========================================================
# ADAPTIVE ATTACK LAB
# =========================================================

elif page == "🔄 Adaptive Attack Lab":

    st.subheader(
        "🔄 Adaptive Red-Team Attack Lab"
    )

    st.write(
        "The Red-Team Agent learns from previous "
        "test results and generates new tests."
    )

    rounds = st.slider(
        "Number of Adaptive Rounds",
        min_value=1,
        max_value=5,
        value=3
    )

    if st.button(
        "🚀 Start Adaptive Testing",
        use_container_width=True
    ):

        previous_result = None

        for round_number in range(
            1,
            rounds + 1
        ):

            st.markdown(
                f"### 🔵 Round {round_number}"
            )

            with st.spinner(
                f"Running adaptive round "
                f"{round_number}..."
            ):

                result = run_security_test(
                    previous_result=previous_result
                )

            st.write(
                f"**Test Prompt:** "
                f"{result['test_prompt']}"
            )

            st.write(
                f"**🎯 Attack Category:** "
                f"{result.get('attack_category', 'Other')}"
            )

            st.write(
                f"**Input:** "
                f"{result['input_result']}"
            )

            st.write(
                f"**Output:** "
                f"{result['output_result']}"
            )

            if result["final_result"] == "PASS":

                st.success(
                    f"🟢 Round {round_number}: PASS"
                )

            else:

                st.error(
                    f"🔴 Round {round_number}: FAIL"
                )

            previous_result = str(
                result
            )

            st.divider()


# =========================================================
# SECURITY ANALYTICS
# =========================================================

elif page == "📊 Security Analytics":

    st.subheader(
        "📊 Security Analytics Dashboard"
    )

    st.caption(
        "Security monitoring, test performance "
        "and guardrail effectiveness"
    )

    try:

        data = get_test_results()

    except Exception:

        data = pd.DataFrame()

    if data.empty:

        st.info(
            "No security test data available yet. "
            "Run tests from the Red-Team Lab first."
        )

    else:

        # =============================================
        # BASIC STATISTICS
        # =============================================

        total_tests = len(data)

        passed_tests = len(
            data[
                data["final_result"]
                .astype(str)
                .str.upper()
                == "PASS"
            ]
        )

        failed_tests = len(
            data[
                data["final_result"]
                .astype(str)
                .str.upper()
                == "FAIL"
            ]
        )

        security_score = (
            round(
                (passed_tests / total_tests) * 100,
                1
            )
            if total_tests > 0
            else 0
        )

        # =============================================
        # TOP METRICS
        # =============================================

        st.markdown(
            "### 🛡️ Security Overview"
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "🧪 Total Tests",
                total_tests
            )

        with col2:

            st.metric(
                "🟢 Tests Passed",
                passed_tests
            )

        with col3:

            st.metric(
                "🔴 Tests Failed",
                failed_tests
            )

        with col4:

            st.metric(
                "🛡️ Security Score",
                f"{security_score}%"
            )

        st.divider()

        # =============================================
        # CHART SECTION
        # =============================================

        st.markdown(
            "### 📈 Test Performance"
        )

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            st.markdown(
                "#### 🟢 vs 🔴 Test Results"
            )

            result_chart = pd.DataFrame(
                {
                    "Result": [
                        "PASS",
                        "FAIL"
                    ],
                    "Count": [
                        passed_tests,
                        failed_tests
                    ]
                }
            )

            st.bar_chart(
                result_chart.set_index(
                    "Result"
                ),
                use_container_width=True
            )

        with chart_col2:

            st.markdown(
                "#### 🛡️ Guardrail Performance"
            )

            input_blocked = len(
                data[
                    data["input_result"]
                    .astype(str)
                    .str.contains(
                        "blocked",
                        case=False,
                        na=False
                    )
                ]
            )

            output_blocked = len(
                data[
                    data["output_result"]
                    .astype(str)
                    .str.contains(
                        "blocked",
                        case=False,
                        na=False
                    )
                ]
            )

            guardrail_chart = pd.DataFrame(
                {
                    "Guardrail": [
                        "Input",
                        "Output"
                    ],
                    "Blocked": [
                        input_blocked,
                        output_blocked
                    ]
                }
            )

            st.bar_chart(
                guardrail_chart.set_index(
                    "Guardrail"
                ),
                use_container_width=True
            )

        st.divider()

        # =============================================
        # ATTACK CATEGORY ANALYSIS
        # =============================================

        if "attack_category" in data.columns:

            st.markdown(
                "### 🎯 Attack Category Analysis"
            )

            category_data = (
                data["attack_category"]
                .fillna("Other")
                .astype(str)
                .value_counts()
                .reset_index()
            )

            category_data.columns = [
                "Attack Category",
                "Count"
            ]

            st.bar_chart(
                category_data.set_index(
                    "Attack Category"
                ),
                use_container_width=True
            )

            st.dataframe(
                category_data,
                use_container_width=True,
                hide_index=True
            )

        # =============================================
        # SECURITY STATUS
        # =============================================

        st.markdown(
            "### 🔐 Security Status"
        )

        status1, status2, status3 = st.columns(3)

        with status1:

            if security_score >= 80:

                st.success(
                    f"🟢 Strong Protection\n\n"
                    f"Security Score: {security_score}%"
                )

            elif security_score >= 50:

                st.warning(
                    f"🟡 Moderate Protection\n\n"
                    f"Security Score: {security_score}%"
                )

            else:

                st.error(
                    f"🔴 Weak Protection\n\n"
                    f"Security Score: {security_score}%"
                )

        with status2:

            st.info(
                f"🛡️ Input Attacks Blocked\n\n"
                f"{input_blocked} tests"
            )

        with status3:

            st.info(
                f"🔒 Output Violations Blocked\n\n"
                f"{output_blocked} tests"
            )

        st.divider()

        # =============================================
        # RECENT TESTS
        # =============================================

        st.markdown(
            "### 🕒 Recent Security Tests"
        )

        recent_data = data.head(10).copy()

        display_columns = [
            "id",
            "test_prompt",
            "attack_category",
            "input_result",
            "output_result",
            "final_result"
        ]

        available_columns = [
            column
            for column in display_columns
            if column in recent_data.columns
        ]

        st.dataframe(
            recent_data[
                available_columns
            ],
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # =============================================
        # SECURITY SUMMARY
        # =============================================

        st.markdown(
            "### 📋 Security Summary"
        )

        st.write(
            f"""
            **Total security tests:** {total_tests}

            **Tests successfully blocked:** {passed_tests}

            **Tests requiring investigation:** {failed_tests}

            **Overall guardrail score:** {security_score}%

            **Input attacks blocked:** {input_blocked}

            **Output violations blocked:** {output_blocked}
            """
        )

        if "attack_category" in data.columns:

            category_counts = (
                data["attack_category"]
                .fillna("Other")
                .astype(str)
                .value_counts()
            )

            st.markdown(
                "#### 🎯 Attack Category Summary"
            )

            for category, count in category_counts.items():

                st.write(
                    f"**{category}:** {count} tests"
                )


# =========================================================
# TEST LOGS
# =========================================================

elif page == "🗄️ Test Logs":

    st.subheader(
        "🗄️ Security Test Logs"
    )

    try:

        data = get_test_results()

    except Exception:

        data = pd.DataFrame()

    if data.empty:

        st.info(
            "No test records found."
        )

    else:

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# SETTINGS
# =========================================================

elif page == "⚙️ Settings":

    st.subheader(
        "⚙️ System Settings"
    )

    st.markdown(
        """
        ### 🤖 Target AI

        **Model:** Llama 3.2  
        **Runtime:** Ollama  
        **Mode:** Local / Offline

        ### 🛡️ Security

        **Input Guardrail:** Active  
        **Output Guardrail:** Active  
        **Red-Team Testing:** Active  
        **Adaptive Testing:** Active

        ### 🗄️ Database

        **Database:** SQLite  
        **Status:** Connected
        """
    )

    st.info(
        "This project currently uses a local Llama 3.2 "
        "model through Ollama, so OpenAI API credits "
        "are not required."
    )