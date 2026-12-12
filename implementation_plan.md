# Delta (SaaS Stock Predictor)

This document outlines the architecture for building a full-stack, pure-Python web application that predicts stock momentum using alternative data (Reddit sentiment) and calculus. The application will include a freemium business model, allowing free users basic access while restricting advanced calculus indicators and live Reddit sentiment to paid subscribers.

## User Review Required

> [!IMPORTANT]
> **Web Framework Decision:** Since you want this to be "only in Python," I highly recommend using **Streamlit**. Streamlit is the industry standard for turning Python data science scripts into beautiful, interactive websites. It is much faster to build than Django or Flask and looks incredibly professional. We will use `streamlit-authenticator` for login and the `stripe` Python package to handle the paid subscriptions. 
> 
> *Do you approve of using Streamlit as the web framework?*

## Open Questions

> [!CAUTION]
> **Stripe Account:** To build a real "paid version," you will eventually need a free Stripe account to process credit cards. For development, we will use Stripe's "Test Mode" so you don't need to put in any real banking info yet. Are you okay with setting up a free Stripe account later when we get to the payment phase?

## Proposed Architecture

### 1. The Tech Stack (Pure Python)
- **Frontend/UI:** `Streamlit`
- **Authentication:** `streamlit-authenticator` (to handle user accounts and separate Free vs. Pro users)
- **Payments:** `stripe` (Python SDK for checkout sessions)
- **Financial Data:** `yfinance`
- **Alternative Data (Scraping):** `praw` (Reddit API)
- **Natural Language Processing:** `vaderSentiment`
- **Calculus & Math:** `numpy` and `pandas`

---

### 2. The Features & Monetization

#### Free Tier (Basic Analysis)
- Search for any stock ticker.
- View live historical charts.
- **Calculus Feature 1 (Velocity):** Calculate the First Derivative ($dy/dt$) of the stock's 30-day moving average to show the current momentum trend (is it growing or shrinking).

#### Pro Tier (Advanced AI & Alternative Data)
- **Calculus Feature 2 (Acceleration):** Calculate the Second Derivative ($d^2y/dt^2$) of the stock. The app will generate automated "Warning Alerts" if a stock is still going up but the acceleration becomes negative (indicating a looming crash).
- **Alternative Data Engine:** Connect to Reddit (`r/WallStreetBets`, `r/stocks`) to pull live discussions about the specific stock.
- **RoBERTa Deep-Learning Sentiment Analysis:** Run the Reddit comments through the advanced, pre-trained RoBERTa model to capture deep context and sarcasm, generating a premium "Alternative Data Hype Score."
- **PyTorch Stock Predictor AI:** Access a custom, homemade neural network that combines stock history, volume, and sentiment features to predict whether the stock price will rise or fall tomorrow.
- **Trending & News Terminal:** A tabbed interface in Streamlit displaying top trending stocks (based on Reddit mentions) and live news articles fetched via `yfinance.Ticker.news`.

---

### 3. Step-by-Step Coding Roadmap

**Phase 1: Getting the Basic Data (Start Here)**
1. Initialize the `app.py` file with Streamlit.
2. Build a sidebar where the user can type in a stock ticker (like "AAPL" or "TSLA").
3. Use the `yfinance` package to download the last 6 months of price history for that ticker.
4. Display a basic line chart on the screen showing the price.

**Phase 2: Making it Look Premium (The UI)**
1. Inject custom CSS to force a sleek, dark mode theme.
2. Upgrade the basic line chart to a `plotly` interactive candlestick chart.
3. Add animated metric cards at the top showing the current price and daily change.
4. Implement `st.tabs` to split the page into "Stock Predictor" and "Trending Stocks & News" sections. Fetch and display latest stock news using `yfinance`'s `.news` API.

**Phase 3: The "Delta" Math (Calculus)**
1. Write a Python function to calculate the 10-day Moving Average (to smooth out stock noise).
2. Write a function using `numpy` to calculate the First Derivative (Velocity/Momentum) of the moving average.
3. Add a visual indicator to the chart (e.g., a green/red background) to show when momentum is positive vs negative.

**Phase 4: Alternative Data (The NLP Engine)**
1. Connect to the Reddit API using `praw`.
2. Write a scraper to pull the top 50 recent posts about the user's selected ticker.
3. Pass the posts through `vaderSentiment` (Free Tier) and `RoBERTa` (Pro Tier) to get average "Hype Scores" (from -1 to +1).
4. Display these scores prominently on the dashboard.

**Phase 5: The Custom PyTorch Neural Network & Stripe**
1. Add `streamlit-authenticator` to require users to log in.
2. Build and train a custom **PyTorch Neural Network** to predict price movements using price history, volume, VADER scores, and RoBERTa scores as features.
3. Lock Phase 3 (Calculus), Phase 4 (RoBERTa Sentiment), and Phase 5 (PyTorch predictions) behind a "Pro" wall.
4. Integrate Stripe Test Mode to allow users to generate a checkout link and buy the Pro version.

## Verification Plan

### Automated Tests
- Run `streamlit run app.py` locally to verify the UI renders correctly.
- Ensure the calculus functions return valid numerical arrays without throwing NaN errors.

### Manual Verification
- Test the Free Tier view to ensure Pro features (Reddit NLP, Second Derivative) are properly hidden or blurred out.
- Simulate a Stripe checkout in Test Mode and verify the user's account upgrades to Pro and unlocks the advanced features.

## Hints, Tips, & Potential Roadblocks

> [!TIP]
> **API Rate Limits:** Both Reddit and Yahoo Finance have "rate limits" (they only let you pull data so many times per minute for free). If you build a script that asks for data every 1 second, they will temporarily block you! We will use "caching" (saving the data temporarily) so we don't make them angry.

> [!WARNING]
> **Securing API Keys:** You will eventually get a secret Reddit API key and a secret Stripe API key. **NEVER** type these directly into `app.py` or push them to GitHub. If a hacker finds your Stripe key on GitHub, they can mess with your payments! We will use a hidden `.env` file to protect them.

> [!NOTE]
> **Calculus "Noise":** The stock market is extremely volatile. If you take the exact derivative of a stock price day-by-day, the graph will look like pure random static. You *must* smooth the data first (using a 10-day Moving Average) before calculating the derivative, otherwise your momentum indicators won't make sense!

## Premium UI/UX Design (Making it Beautiful and Worth Paying For)

If users are paying money, the website cannot look like a standard school project. We will inject custom CSS into Streamlit to implement these specific UI upgrades and make it feel like a professional, jaw-dropping SaaS product:

1. **Rich Aesthetics & Color Palettes:** We will override Streamlit's default colors with a sleek, modern, tailored Dark Mode (e.g., dark slate or deep navy backgrounds, vibrant neon green/red gradients for stock movements, and glassmorphism effects for cards).
2. **Modern Typography:** We will use Google Fonts (like Inter, Outfit, or Roboto) to make the text look sharp and modern, completely replacing the browser defaults.
3. **Interactive Plotly Charts:** Instead of flat, boring images, we will use `plotly` to build interactive charts where users can hover to see exact prices, drag to zoom in on specific dates, and toggle the calculus overlays on and off.
4. **Dynamic Micro-Animations:** We will add CSS hover effects and subtle transitions to buttons, metric cards, and sidebar elements so the interface feels alive and responsive.
5. **Clean Layout:** We will use `st.columns`, `st.tabs`, and `st.sidebar` to organize the dashboard so it isn't just one long scrolling page. Advanced tools will be hidden behind sleek dropdown menus (`st.expander`).
6. **Professional Polish:** We will hide the default "Made with Streamlit" watermark and hamburger menu using custom CSS so nobody knows what framework you used, making it feel like a fully custom-built web app.

## Required Python Packages

To build this, we rely on a specific toolkit of Python libraries. You will install these later, but here is what they do:

1. **`pandas` & `numpy`**: The core data crunchers. Used to organize massive spreadsheets of data and perform the calculus functions.
2. **`yfinance`**: Instantly downloads live and historical stock prices, trading volume, and company financials from Yahoo Finance.
3. **`praw`**: The Python Reddit API Wrapper. Connects to Reddit to download thousands of posts from `r/WallStreetBets` or `r/stocks`.
4. **`vaderSentiment`**: The NLP (Natural Language Processing) brain. It reads social media slang and emojis, scoring text from -1 (negative/sell) to +1 (positive/buy).
5. **`plotly`**: Generates the interactive, high-quality stock charts.
6. **`streamlit` & `stripe`**: The web framework and payment processor to turn the code into a SaaS platform.

## The Ultimate Master Syllabus (All Resources & Info)

To build a Wharton-tier project, you need to master several different domains of computer science and finance. 

> [!TIP]
> **⭐️ Recommended Learning Path (Do These First):**
> If this list looks overwhelming, don't worry! You do not need to do them all at once. Start with exactly these two:
> 1. **[Data Analysis with Python - Full Course](https://www.youtube.com/watch?v=r-uOLxNrNk8)**: This will teach you Pandas, which is the absolute backbone of everything we will do with the stock data.
> 2. **[Algorithmic Trading Using Python](https://www.youtube.com/watch?v=xfzGZB4HhEE)**: Watch the first hour of this to learn how to download stock prices using `yfinance`.
>
> *Once you finish those two, we can start coding Phase 1, and you can learn the rest as we go!*

Here is the absolute "kitchen sink" master list of every single course, tutorial, and documentation you could possibly need to master every piece of this project:

### 1. Python & Data Science (The Foundation)
- **Data Manipulation (Pandas):** [Data Analysis with Python - Full Course](https://www.youtube.com/watch?v=r-uOLxNrNk8) (freeCodeCamp). The absolute best tutorial for learning how to handle massive data arrays.
- **Advanced Numpy (Math):** [Python NumPy For Beginners](https://www.youtube.com/watch?v=QUT1VHiLmmI) (freeCodeCamp). Learn how to do extremely fast calculations on data, which is essential for our derivatives.
- **Kaggle Pandas Micro-Course:** [Kaggle Learn: Pandas](https://www.kaggle.com/learn/pandas). Interactive, bite-sized lessons to test your Pandas skills.

### 2. Quantitative Finance & Calculus
- **Algorithmic Trading & yfinance:** [Algorithmic Trading Using Python](https://www.youtube.com/watch?v=xfzGZB4HhEE) (freeCodeCamp). A massive 4-hour course on using `yfinance` to build real trading bots.
- **Calculus for Finance:** [Derivatives in Finance](https://www.khanacademy.org/math/calculus-1/cs1-derivatives-in-context) (Khan Academy). Review how the first and second derivatives apply to real-world changing rates (like stock momentum).
- **Moving Averages (Smoothing Noise):** [Investopedia: Moving Averages](https://www.investopedia.com/terms/m/movingaverage.asp). A great read on why Quants use moving averages to smooth out volatile stock prices before doing math on them.

### 3. Artificial Intelligence & NLP
- **Intro to Machine Learning:** [Kaggle Learn: Intro to ML](https://www.kaggle.com/learn/intro-to-machine-learning). The best 3-hour interactive crash course on AI.
- **Natural Language Processing (NLP):** [NLP with Python](https://www.youtube.com/watch?v=xvqsFTUsOmc) (freeCodeCamp). Learn how computers read human text and extract sentiment.
- **VADER Sentiment Docs:** [VADER GitHub](https://github.com/cjhutto/vaderSentiment). The official documentation for the exact sentiment analysis engine we are using for the Reddit posts.

### 4. Web Development & Beautiful UI/UX
- **UI/UX Design Fundamentals:** [UI / UX Design Tutorial – Wireframe, Mockup & Design](https://www.youtube.com/watch?v=c9Wg6Cb_YlU) (freeCodeCamp). Master the theory behind making software look "premium."
- **Advanced Streamlit Tricks:** [Build 12 Python Apps with Streamlit](https://www.youtube.com/watch?v=Yk-unX4KnV4) (freeCodeCamp). A masterclass on building interactive web apps purely in Python.
- **Streamlit Official Documentation:** [Streamlit Docs](https://docs.streamlit.io/). Bookmark this! It's incredibly well-written and you'll reference it constantly for things like `st.columns`, `st.sidebar`, and `st.metric`.
- **Plotly Interactive Charts:** [Plotly Python Open Source Graphing Library](https://plotly.com/python/). The documentation for the beautiful, draggable charts we will use instead of static images.

### 5. SaaS Architecture (Making Money)
- **Stripe Payments Integration:** [Accept Payments with Stripe & Python](https://www.youtube.com/watch?v=mC1hV2M7Qo0). A guide on how Stripe checkout sessions work.
- **Environment Variables (.env):** [Python Dotenv](https://pypi.org/project/python-dotenv/). Read this to understand how to hide your secret API keys so hackers don't steal your Stripe or Reddit credentials.

## How to Get Started (Right Now)

1. **Install the Packages:** Open your VS Code terminal and run this exact command to download our toolkit:
   `pip install streamlit pandas numpy yfinance praw vaderSentiment stripe plotly`
2. **Write the First Lines:** Open your empty `app.py` file and type:
   ```python
   import streamlit as st
   st.title("Delta")
   st.write("Welcome to the Free Tier!")
   ```
3. **Run the Website:** In your terminal, run `streamlit run app.py`. A browser window will automatically pop open showing your brand new website running locally!
