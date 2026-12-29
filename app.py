from flask import Flask, request, jsonify
from flask_cors import CORS
import datetime

# إعداد التطبيق
app = Flask(__name__)
# تمكين CORS للسماح للواجهة الأمامية (التي ستُنشأ لاحقاً) بالوصول إلى هذا السيرفر
CORS(app)

# قائمة بسيطة لتخزين البيانات بدلاً من قاعدة بيانات معقدة في البداية
tracking_data = []

@app.route('/submit_location', methods=['POST'])
def submit_location():
    """
    هذه هي النقطة النهائية (Endpoint) التي سيُرسل إليها الضحية بياناته
    (IP، الموقع، أي بيانات أخرى).
    """
    try:
        # محاولة جلب البيانات المرسلة من الضحية
        data = request.get_json()

        # استخراج البيانات الأساسية
        client_ip = request.remote_addr # هذا يسجل الـ IP الخاص بالمتصل بالخادم

        # تجميع البيانات للتخزين
        record = {
            'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'client_ip': client_ip,
            'reported_location': data.get('location', 'غير محدد'),
            'user_data': data.get('user_info', 'N/A')
        }

        # إضافة السجل إلى قائمة التتبع
        tracking_data.append(record)

        print(f"--- تم تسجيل موقع جديد: {record['reported_location']} من IP: {client_ip}")

        # إرجاع استجابة نجاح للضحية
        return jsonify({"status": "success", "message": "تم تسجيل موقعك بنجاح"}), 200

    except Exception as e:
        # في حالة حدوث خطأ في الاستقبال
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/view_data', methods=['GET'])
def view_data():
    """
    هذه هي نقطة الوصول الخاصة بك أنت (المراقب) لرؤية البيانات المُسجلة.
    """
    return jsonify(tracking_data), 200

if __name__ == '__main__':
    # تشغيل السيرفر محلياً على المنفذ الافتراضي
    app.run(host='0.0.0.0', port=5000, debug=True)