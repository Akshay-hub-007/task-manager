import streamlit as st
from streamlit_calendar import calendar

# Sample tasks
tasks = [
    {'name': 'Meeting with John', 'description': 'Discuss project roadmap', 'time': '2025-08-22T14:00:00'},
    {'name': 'Meeting with John', 'description': 'Budget review session', 'time': '2025-08-23T14:00:00'},
    {'name': 'Meeting with Akshay', 'description': 'Code review and planning', 'time': '2025-08-24T12:00:00'},
]

events = []
for task in tasks:
    events.append({
        "title": task["name"],
        "start": task["time"],
        "end": task["time"],
        "extendedProps": {"description": task["description"], "time": task["time"]}
    })

st.title("📅 Task Calendar with Hover Details")

calendar_options = {
    "initialView": "dayGridMonth",
    "editable": False,
    "eventMouseEnter": """function(info) {
        var tooltip = document.createElement("div");
        tooltip.setAttribute("id", "tooltip");
        tooltip.innerHTML = "<b>" + info.event.title + "</b><br>" +
                            info.event.extendedProps.description + "<br>" +
                            "⏰ " + info.event.extendedProps.time;
        tooltip.style.position = "absolute";
        tooltip.style.background = "#222";
        tooltip.style.color = "#fff";
        tooltip.style.padding = "8px";
        tooltip.style.borderRadius = "8px";
        tooltip.style.fontSize = "13px";
        tooltip.style.maxWidth = "200px";
        tooltip.style.boxShadow = "0px 4px 8px rgba(0,0,0,0.3)";
        tooltip.style.zIndex = "1000";
        document.body.appendChild(tooltip);

        document.onmousemove = function(e){
            var tooltip = document.getElementById("tooltip");
            if(tooltip){
                tooltip.style.left = e.pageX + 90 + 'px';
                tooltip.style.top = e.pageY + 15 + 'px';
            }
        }
    }""",
    "eventMouseLeave": """function(info) {
        var tooltip = document.getElementById("tooltip");
        if(tooltip){
            tooltip.remove();
        }
    }"""
}

calendar(events=events, options=calendar_options)
