import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date

from reports import (
    get_monthly_transactions,
    create_csv_report,
    create_excel_report
)

from expense import (
    get_categories,
    add_transaction,
    get_transactions,
    update_transaction,
    delete_transaction
)

from budget import (
    set_budget,
    get_budgets,
    delete_budget
)


from analysis import (
    get_monthly_summary,
    get_category_expenses,
    get_monthly_trends
)



# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)


# --------------------------------
# DISPLAY SUCCESS MESSAGES
# --------------------------------

if "flash_message" in st.session_state:
    st.success(st.session_state.pop("flash_message"))


# --------------------------------
# APPLICATION HEADER
# --------------------------------

st.title("💰 Personal Expense Tracker")

st.caption(
    "Manage your income, expenses and financial transactions."
)

st.divider()


# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Transaction",
        "Manage Transactions",
        "Budget Management",
        "Expense Analysis",
        "Reports"
    ]
)
# --------------------------------
# ADD TRANSACTION PAGE
# --------------------------------

# --------------------------------
# MAIN DASHBOARD
# --------------------------------


# --------------------------------------------
# PREMIUM FINANCIAL DASHBOARD
# --------------------------------------------

if page == "Dashboard":

    # Custom dashboard styling
    st.markdown("""
    <style>

    .stApp {
        background: #0b1120;
        color: #e2e8f0;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: #101a2c;
        border-right: 1px solid #26344b;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .dashboard-hero {
        background: linear-gradient(115deg, #142c40, #123d3c);
        border: 1px solid #275b58;
        border-radius: 18px;
        padding: 30px;
        margin-bottom: 25px;
    }

    .hero-tag {
        color: #6ee7b7;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .hero-title {
        color: #f8fafc;
        font-size: 34px;
        font-weight: 750;
        margin-top: 10px;
    }

    .hero-subtitle {
        color: #c1d5d7;
        font-size: 14px;
        margin-top: 8px;
    }

    .kpi-card {
        background: #141f32;
        border: 1px solid #293950;
        border-radius: 15px;
        padding: 21px;
        min-height: 145px;
        margin-bottom: 12px;
    }

    .kpi-label {
        color: #94a3b8;
        font-size: 12px;
        font-weight: 650;
        letter-spacing: 1px;
    }

    .kpi-value {
        color: #f8fafc;
        font-size: 28px;
        font-weight: 750;
        margin-top: 16px;
    }

    .kpi-caption {
        color: #94a3b8;
        font-size: 12px;
        margin-top: 8px;
    }

    .section-heading {
        color: #f1f5f9;
        font-size: 21px;
        font-weight: 700;
        margin-top: 15px;
        margin-bottom: 14px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #111c2e;
        border-color: #293950;
        border-radius: 15px;
    }

    div[data-testid="stMetric"] {
        background: transparent;
    }

    div[data-testid="stProgressBar"] > div {
        background: #253449;
    }

    </style>
    """, unsafe_allow_html=True)

    # --------------------------------------------
    # HEADER
    # --------------------------------------------

    st.markdown("""
    <div class="dashboard-hero">
        <div class="hero-tag">PERSONAL FINANCE • OVERVIEW</div>
        <div class="hero-title">Your Money, In Focus.</div>
        <div class="hero-subtitle">
            Track your finances, understand your spending
            and stay in control of your budget.
        </div>
    </div>
    """, unsafe_allow_html=True)

    selected_month = st.date_input(
        "Reporting Month",
        value=date.today(),
        key="dashboard_month"
    )

    st.caption(
        f"Financial overview for {selected_month.strftime('%B %Y')}"
    )

    try:

        # --------------------------------------------
        # FINANCIAL SUMMARY
        # --------------------------------------------

        summary = get_monthly_summary(selected_month)

        metrics = [
            (
                "TOTAL INCOME",
                f"₹{summary['total_income']:,.2f}",
                "Money received this month"
            ),
            (
                "TOTAL EXPENSES",
                f"₹{summary['total_expenses']:,.2f}",
                "Money spent this month"
            ),
            (
                "NET SAVINGS",
                f"₹{summary['savings']:,.2f}",
                "Income minus expenses"
            ),
            (
                "SAVINGS RATE",
                f"{summary['savings_rate']:.2f}%",
                "Percentage of income saved"
            )
        ]

        columns = st.columns(4)

        for column, metric in zip(columns, metrics):

            with column:

                st.markdown(
                    f"""
                    <div class="kpi-card">
                        <div class="kpi-label">
                            {metric[0]}
                        </div>
                        <div class="kpi-value">
                            {metric[1]}
                        </div>
                        <div class="kpi-caption">
                            {metric[2]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        if summary["savings"] < 0:

            st.warning(
                "Your expenses are currently higher than your income."
            )

        elif summary["total_income"] > 0:

            st.success(
                "Your income is higher than your expenses."
            )

        else:

            st.info(
                "Add income transactions to start tracking savings."
            )

        # --------------------------------------------
        # CHARTS SECTION
        # --------------------------------------------

        st.markdown(
            '<div class="section-heading">Spending Insights</div>',
            unsafe_allow_html=True
        )

        category_data = get_category_expenses(selected_month)

        trend_data = get_monthly_trends(
            selected_month,
            months=6
        )

        left, right = st.columns([1, 1.25])

        # Category donut chart
        with left:

            with st.container(border=True):

                st.subheader("Expense Breakdown")

                if category_data:

                    category_df = pd.DataFrame(category_data)

                    category_df["total_expense"] = pd.to_numeric(
                        category_df["total_expense"]
                    )

                    fig_pie = px.pie(
                        category_df,
                        names="category_name",
                        values="total_expense",
                        hole=0.68,
                        color_discrete_sequence=[
                            "#34d399",
                            "#38bdf8",
                            "#a78bfa",
                            "#fbbf24",
                            "#fb7185",
                            "#2dd4bf",
                            "#818cf8"
                        ]
                    )

                    fig_pie.update_traces(
                        textinfo="percent",
                        textposition="inside",
                        marker=dict(
                            line=dict(
                                color="#111c2e",
                                width=3
                            )
                        ),
                        hole=0.68
                    )

                    fig_pie.update_layout(
                        template="plotly_dark",
                        height=340,
                        margin=dict(
                            l=10, r=10, t=20, b=10
                        ),
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        legend=dict(
                            orientation="h",
                            y=-0.12
                        )
                    )

                    st.plotly_chart(
                        fig_pie,
                        width="stretch"
                    )

                else:

                    st.info("No expense data available.")

        # Income vs expense chart
        with right:

            with st.container(border=True):

                st.subheader("Income vs Expenses")

                trend_df = pd.DataFrame(trend_data)

                trend_df["income"] = pd.to_numeric(
                    trend_df["income"]
                )

                trend_df["expenses"] = pd.to_numeric(
                    trend_df["expenses"]
                )

                trend_long = trend_df.melt(
                    id_vars=["month"],
                    value_vars=["income", "expenses"],
                    var_name="type",
                    value_name="amount"
                )

                trend_long["type"] = (
                    trend_long["type"]
                    .map({
                        "income": "Income",
                        "expenses": "Expenses"
                    })
                )

                fig_bar = px.bar(
                    trend_long,
                    x="month",
                    y="amount",
                    color="type",
                    barmode="group",
                    color_discrete_map={
                        "Income": "#34d399",
                        "Expenses": "#60a5fa"
                    },
                    labels={
                        "month": "Month",
                        "amount": "Amount (₹)",
                        "type": "Transaction"
                    }
                )

                fig_bar.update_layout(
                    template="plotly_dark",
                    height=340,
                    margin=dict(
                        l=15, r=15, t=20, b=20
                    ),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    legend=dict(
                        orientation="h",
                        y=1.12
                    ),
                    xaxis=dict(
                        showgrid=False
                    ),
                    yaxis=dict(
                        gridcolor="#293950"
                    )
                )

                st.plotly_chart(
                    fig_bar,
                    width="stretch"
                )

        # --------------------------------------------
        # BUDGET OVERVIEW
        # --------------------------------------------

        st.markdown(
            '<div class="section-heading">Budget Performance</div>',
            unsafe_allow_html=True
        )

        budgets = get_budgets(selected_month)

        if budgets:

            budget_df = pd.DataFrame(budgets)

            budget_df["budget_amount"] = pd.to_numeric(
                budget_df["budget_amount"]
            )

            budget_df["actual_expense"] = pd.to_numeric(
                budget_df["actual_expense"]
            )

            budget_df["utilization"] = (
                budget_df["actual_expense"]
                / budget_df["budget_amount"]
                * 100
            )

            total_budget = budget_df["budget_amount"].sum()

            total_spent = budget_df["actual_expense"].sum()

            remaining_budget = total_budget - total_spent

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Allocated Budget",
                f"₹{total_budget:,.2f}"
            )

            col2.metric(
                "Amount Spent",
                f"₹{total_spent:,.2f}"
            )

            col3.metric(
                "Budget Remaining",
                f"₹{remaining_budget:,.2f}"
            )

            if (budget_df["utilization"] > 100).any():

                st.warning(
                    "One or more categories have exceeded their budgets."
                )

            budget_columns = st.columns(2)

            for index, row in budget_df.iterrows():

                with budget_columns[index % 2]:

                    with st.container(border=True):

                        st.write(
                            f"**{row['category_name']}**"
                        )

                        st.write(
                            f"₹{row['actual_expense']:,.2f} "
                            f"of ₹{row['budget_amount']:,.2f}"
                        )

                        utilization = float(row["utilization"])

                        st.progress(
                            min(max(utilization / 100, 0), 1)
                        )

                        if utilization > 100:

                            st.error(
                                f"Exceeded by "
                                f"₹{row['actual_expense'] - row['budget_amount']:,.2f}"
                            )

                        else:

                            st.caption(
                                f"{utilization:.1f}% of budget used"
                            )

        else:

            st.info(
                "No monthly budgets found. Add budgets under Budget Management."
            )

        # --------------------------------------------
        # RECENT TRANSACTIONS
        # --------------------------------------------

        st.markdown(
            '<div class="section-heading">Recent Activity</div>',
            unsafe_allow_html=True
        )

        with st.container(border=True):

            st.subheader("Latest Transactions")

            recent_data = get_transactions(limit=8)

            if recent_data:

                recent_df = pd.DataFrame(recent_data)

                recent_df = recent_df.rename(
                    columns={
                        "transaction_date": "Date",
                        "transaction_type": "Type",
                        "category_name": "Category",
                        "amount": "Amount (₹)",
                        "description": "Description",
                        "payment_method": "Payment Method"
                    }
                )

                recent_df = recent_df.drop(
                    columns=["transaction_id"],
                    errors="ignore"
                )

                st.dataframe(
                    recent_df[
                        [
                            "Date",
                            "Type",
                            "Category",
                            "Amount (₹)",
                            "Description",
                            "Payment Method"
                        ]
                    ],
                    hide_index=True,
                    width="stretch",
                    column_config={
                        "Amount (₹)": st.column_config.NumberColumn(
                            "Amount (₹)",
                            format="₹%.2f"
                        )
                    }
                )

            else:

                st.info("No transactions have been recorded yet.")

    except Exception as e:

        st.error(f"Dashboard error: {e}")


# --------------------------------------------
# EXISTING APPLICATION PAGES
# --------------------------------------------

elif page == "Add Transaction":


    st.header("Add New Transaction")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Expense", "Income"],
        key="add_type"
    )

    try:
        categories = get_categories(transaction_type)

        category_names = [
            item["category_name"]
            for item in categories
        ]

        if not category_names:
            st.warning("No categories available.")
            st.stop()

        with st.form(
            "add_transaction_form",
            clear_on_submit=True
        ):

            col1, col2 = st.columns(2)

            with col1:

                category = st.selectbox(
                    "Category",
                    category_names
                )

                amount = st.number_input(
                    "Amount (₹)",
                    min_value=0.01,
                    value=100.00,
                    step=10.00,
                    format="%.2f"
                )

                transaction_date = st.date_input(
                    "Transaction Date",
                    value=date.today()
                )

            with col2:

                payment_method = st.selectbox(
                    "Payment Method",
                    [
                        "Cash",
                        "UPI",
                        "Debit Card",
                        "Credit Card",
                        "Net Banking",
			"Bank Transfer",
                        "Other"
                    ]
                )

                description = st.text_input(
                    "Description",
                    placeholder="Enter transaction details"
                )

            submitted = st.form_submit_button(
                "Save Transaction",
                use_container_width=True
            )

            if submitted:

                transaction_id = add_transaction(
                    transaction_date=transaction_date,
                    transaction_type=transaction_type,
                    category_name=category,
                    amount=amount,
                    description=description,
                    payment_method=payment_method
                )

                st.session_state["flash_message"] = (
                    f"Transaction #{transaction_id} saved successfully!"
                )

                st.rerun()

    except Exception as e:

        st.error(f"Unable to process transaction: {e}")


# --------------------------------
# MANAGE TRANSACTIONS PAGE
# --------------------------------

elif page == "Manage Transactions":

    st.header("Manage Transactions")

    try:

        transactions = get_transactions(limit=1000)

        if not transactions:

            st.info("No transactions found. Add your first transaction.")

        else:

            st.subheader("Transaction History")

            df = pd.DataFrame(transactions)

            st.caption(
                "Showing the latest 1000 transactions."
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # Select transaction

            st.subheader("Edit or Delete Transaction")

            transaction_map = {
                item["transaction_id"]: item
                for item in transactions
            }

            transaction_ids = list(transaction_map.keys())

            selected_id = st.selectbox(
                "Select Transaction",
                transaction_ids,
                format_func=lambda x: (
                    f"ID: {x} | "
                    f"{transaction_map[x]['category_name']} | "
                    f"₹{transaction_map[x]['amount']}"
                )
            )

            record = transaction_map[selected_id]

            # --------------------------------
            # EDIT TRANSACTION
            # --------------------------------

            st.subheader("Update Transaction")

            transaction_type = st.selectbox(
                "Transaction Type",
                ["Expense", "Income"],
                index=["Expense", "Income"].index(
                    record["transaction_type"]
                ),
                key=f"edit_type_{selected_id}"
            )

            categories = get_categories(transaction_type)

            category_names = [
                item["category_name"]
                for item in categories
            ]

            if not category_names:
                st.warning("No categories available.")
                st.stop()

            current_category = record["category_name"]

            category_index = (
                category_names.index(current_category)
                if current_category in category_names
                else 0
            )

            payment_methods = [
                "Cash",
                "UPI",
                "Debit Card",
                "Credit Card",
                "Net Banking",
		"Bank Transfer",
                "Other"
            ]

            current_payment = (
                record["payment_method"] or "Cash"
            )

            if current_payment not in payment_methods:
                payment_methods.append(current_payment)

            with st.form(
                f"edit_form_{selected_id}"
            ):

                col1, col2 = st.columns(2)

                with col1:

                    edit_category = st.selectbox(
                        "Category",
                        category_names,
                        index=category_index
                    )

                    edit_amount = st.number_input(
                        "Amount (₹)",
                        min_value=0.01,
                        value=float(record["amount"]),
                        step=10.00,
                        format="%.2f"
                    )

                    edit_date = st.date_input(
                        "Transaction Date",
                        value=record["transaction_date"]
                    )

                with col2:

                    edit_payment = st.selectbox(
                        "Payment Method",
                        payment_methods,
                        index=payment_methods.index(
                            current_payment
                        )
                    )

                    edit_description = st.text_input(
                        "Description",
                        value=record["description"] or ""
                    )

                update_button = st.form_submit_button(
                    "Update Transaction",
                    use_container_width=True
                )

                if update_button:

                    result = update_transaction(
                        transaction_id=int(selected_id),
                        transaction_date=edit_date,
                        transaction_type=transaction_type,
                        category_name=edit_category,
                        amount=edit_amount,
                        description=edit_description,
                        payment_method=edit_payment
                    )

                    if result:

                        st.session_state["flash_message"] = (
                            "Transaction updated successfully!"
                        )

                        st.rerun()

                    else:

                        st.error("Transaction not found.")

            # --------------------------------
            # DELETE TRANSACTION
            # --------------------------------

            st.divider()

            st.subheader("Delete Transaction")

            confirm_delete = st.checkbox(
                f"I confirm that I want to delete transaction #{selected_id}",
                key=f"confirm_delete_{selected_id}"
            )

            if st.button(
                "Delete Selected Transaction",
                type="secondary",
                disabled=not confirm_delete
            ):

                result = delete_transaction(
                    int(selected_id)
                )

                if result:

                    st.session_state["flash_message"] = (
                        "Transaction deleted successfully!"
                    )

                    st.rerun()

                else:

                    st.error("Transaction not found.")

    except Exception as e:

        st.error(f"Unable to load transactions: {e}")

# --------------------------------
# BUDGET MANAGEMENT PAGE
# --------------------------------

elif page == "Budget Management":

    st.header("Monthly Budget Management")

    st.caption(
        "Set spending limits and monitor your expenses."
    )

    # Select budget month
    selected_month = st.date_input(
        "Select Budget Month",
        value=date.today(),
        key="selected_budget_month"
    )

    try:

        # --------------------------------
        # SET OR UPDATE BUDGET
        # --------------------------------

        st.subheader("Set Monthly Budget")

        categories = get_categories("Expense")

        category_names = [
            item["category_name"]
            for item in categories
        ]

        if not category_names:

            st.warning("No expense categories available.")

        else:

            with st.form("budget_form"):

                col1, col2 = st.columns(2)

                with col1:

                    category = st.selectbox(
                        "Expense Category",
                        category_names
                    )

                with col2:

                    budget_amount = st.number_input(
                        "Monthly Budget (₹)",
                        min_value=0.01,
                        value=5000.00,
                        step=100.00
                    )

                submitted = st.form_submit_button(
                    "Save / Update Budget",
                    width="stretch"
                )

                if submitted:

                    set_budget(
                        category_name=category,
                        budget_month=selected_month,
                        budget_amount=budget_amount
                    )

                    st.session_state["flash_message"] = (
                        f"{category} budget saved successfully!"
                    )

                    st.rerun()

        st.divider()

        # --------------------------------
        # VIEW BUDGETS
        # --------------------------------

        st.subheader("Budget Overview")

        budgets = get_budgets(selected_month)

        if budgets:

            df = pd.DataFrame(budgets)

            df["budget_amount"] = pd.to_numeric(
                df["budget_amount"]
            )

            df["actual_expense"] = pd.to_numeric(
                df["actual_expense"]
            )

            df["remaining_budget"] = (
                df["budget_amount"] - df["actual_expense"]
            )

            df["utilization"] = (
                df["actual_expense"] /
                df["budget_amount"] * 100
            )

            df["status"] = df["utilization"].apply(
                lambda x:
                    "Over Budget" if x > 100
                    else "Near Limit" if x >= 80
                    else "Within Budget"
            )

            # Summary metrics

            total_budget = df["budget_amount"].sum()

            total_spent = df["actual_expense"].sum()

            remaining = total_budget - total_spent

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Budget",
                f"₹{total_budget:,.2f}"
            )

            col2.metric(
                "Total Spent",
                f"₹{total_spent:,.2f}"
            )

            col3.metric(
                "Remaining Budget",
                f"₹{remaining:,.2f}"
            )

            st.divider()

            # Budget table

            display_df = df[
                [
                    "category_name",
                    "budget_amount",
                    "actual_expense",
                    "remaining_budget",
                    "utilization",
                    "status"
                ]
            ].copy()

            display_df.columns = [
                "Category",
                "Monthly Budget (₹)",
                "Actual Expense (₹)",
                "Remaining (₹)",
                "Utilisation (%)",
                "Status"
            ]

            st.dataframe(
                display_df,
                hide_index=True,
                width="stretch"
            )

            # Budget utilisation bars

            st.subheader("Category-wise Budget Utilisation")

            for _, row in df.iterrows():

                st.write(
                    f"**{row['category_name']}** "
                    f"- {row['utilization']:.1f}%"
                )

                st.progress(
                    min(
                        max(float(row["utilization"]) / 100, 0),
                        1
                    )
                )

                if row["utilization"] > 100:

                    st.error(
                        f"{row['category_name']} "
                        "budget exceeded!"
                    )

        else:

            st.info(
                "No budgets found for this month. "
                "Set your first budget above."
            )

        st.divider()

        # --------------------------------
        # DELETE BUDGET
        # --------------------------------

        st.subheader("Delete Budget")

        if budgets:

            budget_options = {
                item["budget_id"]: item["category_name"]
                for item in budgets
            }

            selected_budget_id = st.selectbox(
                "Select Budget to Delete",
                list(budget_options.keys()),
                format_func=lambda x: (
                    f"ID: {x} - {budget_options[x]}"
                )
            )

            confirm_delete = st.checkbox(
                "I confirm that I want to delete this budget."
            )

            if st.button(
                "Delete Budget",
                disabled=not confirm_delete
            ):

                deleted = delete_budget(
                    int(selected_budget_id)
                )

                if deleted:

                    st.session_state["flash_message"] = (
                        "Budget deleted successfully!"
                    )

                    st.rerun()

                else:

                    st.error("Budget not found.")

    except Exception as e:

        st.error(f"Budget management error: {e}")

# --------------------------------
# EXPENSE ANALYSIS PAGE
# --------------------------------

elif page == "Expense Analysis":

    st.header("Expense Analysis")

    st.caption(
        "Understand your income, expenses and savings."
    )

    # Select analysis month
    selected_month = st.date_input(
        "Select Month",
        value=date.today(),
        key="analysis_month"
    )

    try:

        # --------------------------------
        # FINANCIAL SUMMARY
        # --------------------------------

        summary = get_monthly_summary(selected_month)

        st.subheader("Monthly Financial Summary")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Income",
            f"₹{summary['total_income']:,.2f}"
        )

        col2.metric(
            "Total Expenses",
            f"₹{summary['total_expenses']:,.2f}"
        )

        col3.metric(
            "Total Savings",
            f"₹{summary['savings']:,.2f}"
        )

        col4.metric(
            "Savings Rate",
            f"{summary['savings_rate']:.2f}%"
        )

        if summary["savings"] < 0:

            st.warning(
                "Your expenses are higher than your income."
            )

        elif summary["total_income"] == 0:

            st.info(
                "Add income transactions to calculate your savings rate."
            )

        else:

            st.success(
                "Your income is higher than your expenses."
            )

        st.divider()

        # --------------------------------
        # CATEGORY-WISE EXPENSE ANALYSIS
        # --------------------------------

        st.subheader("Category-wise Expense Analysis")

        category_data = get_category_expenses(selected_month)

        if category_data:

            category_df = pd.DataFrame(category_data)

            category_df["total_expense"] = pd.to_numeric(
                category_df["total_expense"]
            )

            fig_category = px.bar(
                category_df,
                x="total_expense",
                y="category_name",
                orientation="h",
                title="Expenses by Category",
                labels={
                    "total_expense": "Expense Amount (₹)",
                    "category_name": "Category"
                },
                text="total_expense"
            )

            fig_category.update_layout(
                yaxis={
                    "categoryorder": "total ascending"
                },
                height=400
            )

            st.plotly_chart(
                fig_category,
                width="stretch"
            )

            st.subheader("Expense Details")

            display_df = category_df.rename(
                columns={
                    "category_name": "Category",
                    "total_expense": "Total Expense (₹)"
                }
            )

            st.dataframe(
                display_df[
                    ["Category", "Total Expense (₹)"]
                ],
                hide_index=True,
                width="stretch"
            )

        else:

            st.info(
                "No expense transactions available for this month."
            )

        st.divider()

        # --------------------------------
        # MONTHLY FINANCIAL TRENDS
        # --------------------------------

        st.subheader("Six-Month Financial Trends")

        trend_data = get_monthly_trends(
            selected_month,
            months=6
        )

        trend_df = pd.DataFrame(trend_data)

        trend_df["income"] = pd.to_numeric(
            trend_df["income"]
        )

        trend_df["expenses"] = pd.to_numeric(
            trend_df["expenses"]
        )

        fig_trend = px.line(
            trend_df,
            x="month",
            y=["income", "expenses"],
            markers=True,
            title="Monthly Income vs Expenses",
            labels={
                "month": "Month",
                "value": "Amount (₹)",
                "variable": "Financial Type"
            }
        )

        fig_trend.update_layout(
            height=450
        )

        st.plotly_chart(
            fig_trend,
            width="stretch"
        )

        st.success(
            "Expense analysis generated successfully!"
        )

    except Exception as e:

        st.error(
            f"Unable to generate expense analysis: {e}"
        )



# --------------------------------------------
# REPORTS PAGE
# --------------------------------------------

elif page == "Reports":

    st.title("Financial Reports")

    st.caption(
        "Generate and download your monthly financial reports."
    )

    st.divider()

    # Select report month
    selected_month = st.date_input(
        "Select Report Month",
        value=date.today(),
        key="report_month"
    )

    try:

        # Retrieve report information
        transactions = get_monthly_transactions(
            selected_month
        )

        summary = get_monthly_summary(
            selected_month
        )

        # --------------------------------
        # REPORT SUMMARY
        # --------------------------------

        st.subheader("Monthly Summary")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Income",
            f"₹{summary['total_income']:,.2f}"
        )

        col2.metric(
            "Total Expenses",
            f"₹{summary['total_expenses']:,.2f}"
        )

        col3.metric(
            "Net Savings",
            f"₹{summary['savings']:,.2f}"
        )

        col4.metric(
            "Savings Rate",
            f"{summary['savings_rate']:.2f}%"
        )

        st.divider()

        # --------------------------------
        # TRANSACTION PREVIEW
        # --------------------------------

        st.subheader("Transaction Details")

        st.write(
            f"Total Transactions: {len(transactions)}"
        )

        if not transactions.empty:

            st.dataframe(
                transactions,
                hide_index=True,
                width="stretch"
            )

        else:

            st.info(
                "No transactions found for this month."
            )

        st.divider()

        # --------------------------------
        # DOWNLOAD REPORTS
        # --------------------------------

        st.subheader("Download Reports")

        csv_data = create_csv_report(
            selected_month
        )

        excel_data = create_excel_report(
            selected_month
        )

        month_name = selected_month.strftime("%Y_%m")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### CSV Report")

            st.caption(
                "Contains all transactions for the selected month."
            )

            st.download_button(
                label="Download CSV",
                data=csv_data,
                file_name=f"expense_report_{month_name}.csv",
                mime="text/csv",
                width="stretch"
            )

        with col2:

            st.markdown("### Excel Report")

            st.caption(
                "Contains four worksheets with financial details."
            )

            st.download_button(
                label="Download Excel",
                data=excel_data,
                file_name=f"expense_report_{month_name}.xlsx",
                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "spreadsheetml.sheet"
                ),
                width="stretch"
            )

        st.divider()

        st.subheader("Excel Report Contents")

        report_contents = [
            {
                "Worksheet": "Transactions",
                "Description": "Monthly income and expense records"
            },
            {
                "Worksheet": "Monthly Summary",
                "Description": "Income, expenses, savings and savings rate"
            },
            {
                "Worksheet": "Category Expenses",
                "Description": "Category-wise spending details"
            },
            {
                "Worksheet": "Budget Overview",
                "Description": "Budget amount, actual spending and remaining budget"
            }
        ]

        st.dataframe(
            pd.DataFrame(report_contents),
            hide_index=True,
            width="stretch"
        )

    except Exception as e:

        st.error(f"Unable to generate reports: {e}")
