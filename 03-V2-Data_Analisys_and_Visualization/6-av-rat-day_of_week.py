import justpy as jp

import pandas as pd
from datetime import datetime
from pytz import utc

chart_def = """
{
    chart: {
        type: 'spline',
        inverted: false
    },
    title: {
        text: 'Monthly Average'
    },
    subtitle: {
        text: 'According to the data review Analysis'
    },
    xAxis: {
        reversed: false,
        title: {
            enabled: true,
            text: 'Monthly-per-Year'
        },
        labels: {
            format: '{value} km'
        },
        accessibility: {
            rangeDescription: 'Range: 0 to 80 km.'
        },
        maxPadding: 0.05,
        showLastLabel: true
    },
    yAxis: {
        title: {
            text: 'Average Rating'
        },
        labels: {
            format: '{value}°'
        },
        accessibility: {
            rangeDescription: 'Range: -90°C to 20°C.'
        },
        lineWidth: 2
    },
    legend: {
        enabled: false
    },
    tooltip: {
        headerFormat: '<b>{series.name}</b><br/>',
        pointFormat: '{point.x} m: {point.y}'
    },
    plotOptions: {
        spline: {
            marker: {
                enable: false
            }
        }
    },
    series: [{
        name: 'Rating',
        data: [
            [0, 15], [10, -50], [20, -56.5], [30, -46.5], [40, -22.1],
            [50, -2.5], [60, -27.7], [70, -55.7], [80, -76.5]
        ]

    }]
}
"""
data = pd.read_csv('./Seccion_21_App_3_(Part_2)_Data_Analysis_and_Visualization_in_Browser_Interactive_Plots/reviews.csv', parse_dates=['Timestamp'])

data['Weekday'] = data['Timestamp'].dt.strftime('%A')
data['DayNumber'] = data['Timestamp'].dt.strftime('%w')
weekday_average = data.groupby(['Weekday', 'DayNumber']).mean(numeric_only=True)
weekday_average = weekday_average.sort_values('DayNumber')

def app():
    wp = jp.QuasarPage()
    h1 = jp.QDiv(a=wp, text="Analysis of Course Reviews", classes="text-h3 text-center q-pa-md")
    p1 = jp.QDiv(a=wp, text="These graphs represent course reviews analysis")

    hc = jp.HighCharts(a=wp, options=chart_def)
    hc.options.xAxis.categories = list(weekday_average.index)
    hc.options.series[0].data = list(weekday_average['Rating'])
    
    return wp

jp.justpy(app)