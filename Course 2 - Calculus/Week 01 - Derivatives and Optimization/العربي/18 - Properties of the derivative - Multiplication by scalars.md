# 18 - Properties of the derivative - Multiplication by scalars

دلوقتي قواعد بناء derivatives functions معقدة من بسيطة: scalar multiplication و sum و product و chain. أول واحدة الأسهل.

لو $f = c \cdot g$ لثابت $c$، إذن:

$$f'(x) = c \cdot g'(x)$$

ليه: قارن $y = x^2$ بـ $y = 2x^2$. على $x^2$، الـ secant من $(1,1)$ لـ $(2,4)$ slope بتاعه $\frac{4-1}{2-1} = 3$. على $2x^2$ النقط المقابلة $(1,2)$ و $(2,8)$، slope $\frac{8-2}{2-1} = 6$ — الضعف بالضبط. الـ run متغيرش، الـ rise اتضاعف، فكل secant slopes بتتضاعف؛ بأخد الـ limit، الـ tangent slope كمان بيتضاعف: عند $x=1$ بيروح من 2 لـ 4.

الصورة: ضرب function في $c$ بيمط رسمها رأسياً بمعامل $c$، فكل الـ slopes بتتدرج بـ $c$. بيشتغل لأي ثابت، بما فيه السالب (اللي بيقلب الرسم وإشارة كل slope).

استخدام سريع: $(5x^3)' = 5 \cdot 3x^2 = 15x^2$. تحقق عددي في `week01_code.py`: $(2x^2)'$ عند $x = 1.3$ يساوي $5.2 = 4 \times 1.3$.
