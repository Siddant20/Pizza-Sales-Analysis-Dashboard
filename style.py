def title_style(title, icon = '🍕'):
    return f"""
        <div style = '
            font-size: 3em;
            font-family: Cursive;
            font-weight: bold;
            text-align: center;
        '>
            <span style = "color: Orange" >{title} </span> {icon}
        </div>
    """

def kpi_style(label, value):
    return f"""
        <div style = "text-align: center;">
            <div style="font-size: 1.0em, font-family: Arial; margin: 20px 0;">
                {label}
            </div>
            <div style ="font-weight: bold; font-size: 1.3em; margin-bottom: 20px;">
                {value}
            </div>  
        </div>
"""