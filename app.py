import streamlit as st
from routes import find_routes, total_fare, travel_time

st.title("Travel Planner")

cities = ["Thrissur", "Coimbatore", "Bengaluru"]
origin = st.selectbox("From", cities)
destination = st.selectbox("To", cities)

if st.button("Search"):
    if origin == destination:
        st.error("From and To can't be the same")
    else:
        routes = find_routes(origin, destination)

        if not routes:
            st.warning("No routes found")
        else:
            for route in routes:
                for trip in route:
                    st.write(trip["from"], trip["departs"], "→",
                             trip["to"], trip["arrives"], "by", trip["mode"])
                st.write("Fare:", total_fare(route), "| Minutes:", travel_time(route))
                st.divider()