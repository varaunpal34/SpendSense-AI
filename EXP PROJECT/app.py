
import os
import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest
import plotly.express as px
# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SpendSense AI",
    page_icon="💰",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM PROFESSIONAL UI STYLING
# --------------------------------------------------

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background-color: #F7F9FC;
    }

     /* Main headings */
    h1, h2, h3 {
        color: #172554;
        font-weight: 700;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E2E8F0;
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #172554;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        border: none;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
    }

</style>
""", unsafe_allow_html=True)

DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "user_transactions.csv")

os.makedirs(DATA_FOLDER, exist_ok=True)


# --------------------------------------------------
# 2. TRANSACTION CATEGORIZATION
# --------------------------------------------------

def categorize_transaction(description):

    text = str(description).lower()

    if any(word in text for word in ["grocery", "supermarket"]):
        return "Groceries"

    elif any(word in text for word in ["petrol", "fuel", "taxi", "bus"]):
        return "Transport"

    elif any(word in text for word in ["restaurant", "food", "zomato", "swiggy"]):
        return "Food"

    elif any(word in text for word in ["electricity", "internet", "recharge", "bill"]):
        return "Utilities"

    elif any(word in text for word in ["shopping", "amazon", "flipkart"]):
        return "Shopping"

    elif any(word in text for word in ["medical", "pharmacy", "hospital"]):
        return "Healthcare"

    elif any(word in text for word in ["salary", "freelance", "income"]):
        return "Income"

    else:
        return "Others"


# --------------------------------------------------
# 3. CLEAN AND VALIDATE TRANSACTIONS
# --------------------------------------------------

def clean_transactions(data):

    required_columns = [
        "date",
        "description",
        "amount",
        "type"
    ]

    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing columns: " + ", ".join(missing_columns)
        )

    data = data.copy()

    # Validate dates
    data["date"] = pd.to_datetime(
        data["date"],
        errors="coerce"
    )

    # Validate amounts
    data["amount"] = pd.to_numeric(
        data["amount"],
        errors="coerce"
    )

    # Validate descriptions
    data["description"] = (
        data["description"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    # Validate transaction types
    data["type"] = (
        data["type"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Remove invalid transactions
    data = data.dropna(
        subset=["date", "amount"]
    )

    data = data[
        (data["amount"] > 0) &
        (data["description"] != "") &
        (data["type"].isin(["Income", "Expense"]))
    ].copy()

    # Categorise valid transactions
    data["category"] = data["description"].apply(
        categorize_transaction
    )

    return data[
        required_columns + ["category"]
    ]



# --------------------------------------------------
# 4. LOAD OR CREATE TRANSACTION DATABASE
# --------------------------------------------------

if os.path.exists(DATA_FILE):

    df = pd.read_csv(DATA_FILE)

else:

    original_file = "data/categorized_transactions.csv"

    if os.path.exists(original_file):
        original_data = pd.read_csv(original_file)
        df = clean_transactions(original_data)
    else:
        df = pd.DataFrame(
            columns=[
                "date", "description", "amount",
                "type", "category"
            ]
        )

    df.to_csv(DATA_FILE, index=False)


# Clean existing saved data
if not df.empty:
    df = clean_transactions(df)
    df.to_csv(DATA_FILE, index=False)


# --------------------------------------------------

# --------------------------------------------------
# 5. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.markdown(
    """
    <div style="text-align:center; padding:15px 5px;">
        <div style="font-size:38px;">💰</div>
        <h2 style="color:white; margin-bottom:0;">
            SpendSense AI
        </h2>
        <p style="color:#CBD5E1; font-size:12px;">
            Smart Personal Finance Analytics
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.markdown("### MENU")

page = st.sidebar.radio(
    "Select a page",
    [
        "Dashboard",
        "Add Transactions",
        "Transactions",
        "AI Detection"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("### PROJECT STATUS")

st.sidebar.metric(
    "Total Transactions",
    len(df)
)

st.sidebar.caption(
    "AI-powered spending behaviour analysis"
)

st.sidebar.divider()

st.sidebar.caption(
    "SpendSense AI | Final Year Project"
)

# --------------------------------------------------
# 6. APPLICATION TITLE
# --------------------------------------------------

st.title("💰 SpendSense AI")

st.caption(
    "Understand your money. Analyse your spending. "
    "Make smarter financial decisions."
)


# --------------------------------------------------
# 7. DASHBOARD
# --------------------------------------------------


if page == "Dashboard":

    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg, #172554, #2563EB);
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 25px;
        ">
            <h1 style="color:white; margin-bottom:5px;">
                Welcome to SpendSense AI 💰
            </h1>
            <p style="color:#DBEAFE; font-size:16px;">
                Understand your spending. Track your finances.
                Make smarter financial decisions.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Financial Overview")


    if df.empty:

        st.info("Add transactions to see your dashboard.")

    else:

        total_income = df[
            df["type"] == "Income"
        ]["amount"].sum()

        total_expenses = df[
            df["type"] == "Expense"
        ]["amount"].sum()

        balance = total_income - total_expenses

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Income",
            f"₹{total_income:,.2f}"
        )

        col2.metric(
            "Total Expenses",
            f"₹{total_expenses:,.2f}"
        )

        col3.metric(
            "Remaining Balance",
            f"₹{balance:,.2f}"
        )

        st.divider()

        st.subheader("Spending by Category")

        expenses = df[df["type"] == "Expense"]

       
        if not expenses.empty:

            category_expenses = (
                expenses.groupby("category", as_index=False)["amount"]
                .sum()
            )

            fig = px.pie(
                category_expenses,
                names="category",
                values="amount",
                title="Expense Distribution by Category",
                hole=0.4
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("No expense transactions available.")



        st.divider()

        st.subheader("Monthly Spending Analysis")

        monthly_data = df.copy()

        monthly_data["date"] = pd.to_datetime(
            monthly_data["date"]
        )

        monthly_data["month"] = (
            monthly_data["date"].dt.strftime("%Y-%m")
        )

        monthly_expenses = (
            monthly_data[
                monthly_data["type"] == "Expense"
            ]
            .groupby("month")["amount"]
            .sum()
        )

        if not monthly_expenses.empty:
            st.line_chart(monthly_expenses)

        st.divider()

        st.subheader("Recent Transactions")

        recent = df.copy()
        recent["date"] = pd.to_datetime(recent["date"])

        st.dataframe(
            recent.sort_values(
                "date", ascending=False
            ).head(10),
            use_container_width=True
        )

        # ------------------------------------------
        # SMART FINANCIAL INSIGHTS
        # ------------------------------------------

        st.divider()

        st.header("Smart Financial Insights")

        if total_expenses > 0:

            # Highest spending category
            category_expenses = (
                expenses.groupby("category")["amount"].sum()
            )

            highest_category = category_expenses.idxmax()
            highest_amount = category_expenses.max()

            st.subheader("Your Spending Behaviour")

            st.info(
                f"Your highest spending category is "
                f"{highest_category}, with expenses of "
                f"₹{highest_amount:,.2f}."
            )

            # Savings rate
            if total_income > 0:

                savings_rate = (
                    (total_income - total_expenses)
                    / total_income
                ) * 100

                st.metric(
                    "Savings Rate",
                    f"{savings_rate:.2f}%"
                )

                if savings_rate >= 20:

                    st.success(
                        "Good job! Your savings rate is 20% or higher."
                    )

                elif savings_rate >= 0:

                    st.warning(
                        "Your savings rate is below 20%. "
                        "Try to reduce unnecessary expenses."
                    )

                else:

                    st.error(
                        "Your expenses exceed your income. "
                        "Review your spending."
                    )

            # Spending recommendation
            st.subheader("Personalised Recommendations")

            if highest_amount > total_expenses * 0.40:

                st.warning(
                    f"More than 40% of your expenses are in "
                    f"{highest_category}. Consider reviewing "
                    "this category."
                )

            else:

                st.success(
                    "Your spending is reasonably distributed "
                    "across categories."
                )

        else:

            st.info(
                "Add expense transactions to receive financial insights."
            )


# --------------------------------------------------
# 8. ADD TRANSACTIONS MANUALLY
# --------------------------------------------------

elif page == "Add Transactions":

    st.header("Add a New Transaction")

    st.write(
        "Enter your income or expenses below."
    )

    with st.form("transaction_form"):

        transaction_date = st.date_input(
            "Transaction Date"
        )

        description = st.text_input(
            "Description",
            placeholder="Example: Grocery shopping"
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=100.0
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["Expense", "Income"]
        )

        submitted = st.form_submit_button(
            "Save Transaction",
            use_container_width=True
        )

       
        if submitted:

            if not description.strip():

                st.error("Please enter a description.")

            elif amount <= 0:

                st.error("Amount must be greater than zero.")

            elif transaction_type not in ["Income", "Expense"]:

                st.error("Invalid transaction type.")

            else:

                new_transaction = pd.DataFrame([{
                    "date": str(transaction_date),
                    "description": description.strip(),
                    "amount": amount,
                    "type": transaction_type
                }])

                new_transaction = clean_transactions(
                    new_transaction
                )

                updated_data = pd.concat(
                    [df, new_transaction],
                    ignore_index=True
                )

                updated_data = updated_data.drop_duplicates()

                updated_data.to_csv(
                    DATA_FILE,
                    index=False
                )

                st.success(
                    "Transaction saved successfully!"
                )

                st.rerun()

    st.divider()

    st.subheader("Upload Bank Transaction CSV")

    st.write(
        "You can also upload a CSV file containing your transactions."
    )

    template = pd.DataFrame({
        "date": ["2026-12-01", "2026-12-02"],
        "description": ["Salary", "Grocery Store"],
        "amount": [25000, 850],
        "type": ["Income", "Expense"]
    })

    st.download_button(
        "Download CSV Template",
        template.to_csv(index=False).encode("utf-8"),
        "SpendSense_Template.csv",
        "text/csv"
    )

    uploaded_file = st.file_uploader(
        "Choose your transaction CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            uploaded_data = pd.read_csv(uploaded_file)

            st.write("Preview of uploaded data:")

            st.dataframe(
                uploaded_data.head(),
                use_container_width=True
            )

        
            if st.button("Import Transactions"):

                required_columns = [
                    "date",
                    "description",
                    "amount",
                    "type"
                ]

                if not all(
                    column in uploaded_data.columns
                    for column in required_columns
                ):

                    st.error(
                        "CSV must contain: date, description, amount and type."
                    )

                else:

                    cleaned_upload = clean_transactions(
                        uploaded_data
                    )

                    if cleaned_upload.empty:

                        st.error(
                            "No valid transactions found in the CSV."
                        )

                    else:

                        updated_data = pd.concat(
                            [df, cleaned_upload],
                            ignore_index=True
                        )

                        updated_data = updated_data.drop_duplicates()

                        updated_data.to_csv(
                            DATA_FILE,
                            index=False
                        )

                        st.success(
                            f"{len(cleaned_upload)} valid transactions processed."
                        )

                        st.rerun()

        except Exception as error:

            st.error(f"Could not import CSV: {error}")


# --------------------------------------------------
# 9. TRANSACTION HISTORY
# --------------------------------------------------

elif page == "Transactions":

    st.header("All Transactions")

    if df.empty:

        st.info("No transactions have been added yet.")

    else:

        # Search transactions
        search = st.text_input(
            "Search by description"
        )

        # Filter by transaction type
        transaction_filter = st.selectbox(
            "Filter by transaction type",
            ["All", "Income", "Expense"]
        )

        # Filter by category
        categories = ["All"] + sorted(
            df["category"].dropna().unique().tolist()
        )

        category_filter = st.selectbox(
            "Filter by category",
            categories
        )

        # Apply filters
        filtered_df = df.copy()

        if search:
            filtered_df = filtered_df[
                filtered_df["description"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        if transaction_filter != "All":
            filtered_df = filtered_df[
                filtered_df["type"] == transaction_filter
            ]

        if category_filter != "All":
            filtered_df = filtered_df[
                filtered_df["category"] == category_filter
            ]

        # Display results
        st.subheader("Filtered Transactions")

        st.write(
            f"Transactions found: {len(filtered_df)}"
        )

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        # Download filtered results
        csv = filtered_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Filtered Transactions",
            csv,
            "SpendSense_Filtered_Report.csv",
            "text/csv"
        )



# --------------------------------------------------
# 10. AI UNUSUAL SPENDING DETECTION
# --------------------------------------------------

elif page == "AI Detection":

    st.header("AI Unusual Spending Detection")

    st.write(
        "Analyse expense transactions using the "
        "Isolation Forest machine learning algorithm."
    )

    # Analyse expenses separately
    expenses = df[df["type"] == "Expense"].copy()

    if len(expenses) < 5:

        st.warning(
            "Add at least 5 expense transactions "
            "to run anomaly detection."
        )

    else:

        # Prepare date features
        expenses["date"] = pd.to_datetime(
            expenses["date"]
        )

        expenses["day_of_week"] = (
            expenses["date"].dt.day_of_week
        )

        expenses["day_of_month"] = (
            expenses["date"].dt.day
        )

        # Convert categories into numerical values
        expenses["category_code"] = (
            expenses["category"].astype("category").cat.codes
        )

        # Select machine learning features
        X = expenses[
            [
                "amount",
                "day_of_week",
                "day_of_month",
                "category_code"
            ]
        ]

        # Train Isolation Forest
        model = IsolationForest(
            contamination=0.10,
            random_state=42
        )

        model.fit(X)

        # Predict unusual transactions
        expenses["anomaly"] = model.predict(X)

        expenses["anomaly_status"] = (
            expenses["anomaly"].map({
                1: "Normal",
                -1: "Unusual"
            })
        )

        # Calculate summary
        total_transactions = len(expenses)

        unusual = expenses[
            expenses["anomaly_status"] == "Unusual"
        ]

        normal = expenses[
            expenses["anomaly_status"] == "Normal"
        ]

        unusual_count = len(unusual)
        normal_count = len(normal)

        unusual_percentage = (
            unusual_count / total_transactions
        ) * 100

        # Display four metrics
        st.divider()

        st.subheader("Detection Summary")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Analysed",
            total_transactions
        )

        col2.metric(
            "Normal",
            normal_count
        )

        col3.metric(
            "Unusual",
            unusual_count
        )

        col4.metric(
            "Unusual Percentage",
            f"{unusual_percentage:.1f}%"
        )

        st.divider()

        # Visual summary
        st.subheader("Normal vs Unusual Expenses")

        chart_data = pd.DataFrame({
            "Transaction Type": ["Normal", "Unusual"],
            "Count": [normal_count, unusual_count]
        })

        st.bar_chart(
            chart_data.set_index("Transaction Type")
        )

        st.divider()

        # Display unusual transactions
        st.subheader("Transactions Flagged for Review")

        if not unusual.empty:

            st.warning(
                f"{unusual_count} transactions have been "
                "flagged as unusual. Please review them."
            )

            st.dataframe(
                unusual[
                    [
                        "date",
                        "description",
                        "amount",
                        "category",
                        "anomaly_status"
                    ]
                ],
                use_container_width=True
            )

        else:

            st.success(
                "No unusual transactions were detected."
            )

        # Display normal transactions
        with st.expander("View Normal Transactions"):

            st.dataframe(
                normal[
                    [
                        "date",
                        "description",
                        "amount",
                        "category",
                        "anomaly_status"
                    ]
                ],
                use_container_width=True
            )

        st.caption(
            "Isolation Forest flags statistically unusual "
            "spending patterns. These alerts do not mean fraud."
        )

# --------------------------------------------------
# 11. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SpendSense AI | Academic FinTech Project | "
    "Machine Learning Based Spending Analysis"
)

# --------------------------------------------------
#  FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748B; padding:10px;">
        <p><b>SpendSense AI</b> | Intelligent Personal Finance Analysis</p>
        <p style="font-size:12px;">
            Built with Python, Streamlit, Pandas and Machine Learning
        </p>
        <p style="font-size:11px;">
            Academic Final Year Project
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
