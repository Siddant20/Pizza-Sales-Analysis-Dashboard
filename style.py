def title_style(title, icon = '🍕'):
    return f"""
        <div style = '
            font-size: 3em;
            font-family: Cursive;
            font-weight: bold;
            text-align: center;
        '>
            <marquee> <span style = "color: Orange" >{title} </span> {icon}</marquee>
        </div>
    """