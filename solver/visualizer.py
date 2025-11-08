import matplotlib.pyplot as plt
import io, base64

def generate_chart(data, title="Chart"):
    plt.figure(figsize=(5,3))
    data.plot(kind='bar')
    plt.title(title)
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    return base64.b64encode(buf.read()).decode('utf-8')
