<h2>说明</h2>

<span style="font-family:&quot;font-size:medium;">Modulo Solitaire is a game that can be played when you are bored. You can even play it without a phone, just on paper. First, you pick a number&nbsp;</span>m<span style="font-family:&quot;font-size:medium;">. Then you pick two sequences of numbers&nbsp;</span>a<sub>i</sub><span style="font-family:&quot;font-size:medium;">&nbsp;and&nbsp;</span>b<sub>i</sub><span style="font-family:&quot;font-size:medium;">. Finally, you pick a starting number&nbsp;</span>s<sub>0</sub><span style="font-family:&quot;font-size:medium;">. Now, your goal is to go from&nbsp;</span>s<sub>0</sub><span style="font-family:&quot;font-size:medium;">&nbsp;to 0 in as few moves as possible. In each move, you choose an&nbsp;</span>i<span style="font-family:&quot;font-size:medium;">, then multiply your current number by&nbsp;</span>a<sub>i</sub><span style="font-family:&quot;font-size:medium;">, add&nbsp;</span>b<sub>i</sub><span style="font-family:&quot;font-size:medium;">&nbsp;to it, and reduce the result modulo&nbsp;</span>m<span style="font-family:&quot;font-size:medium;">. That is,&nbsp;</span>s<sub>j</sub>&nbsp;= (s<sub>j-1</sub>&nbsp;* a<sub>i<sub>j</sub></sub>&nbsp;+ b<sub>i<sub>j</sub></sub>) % m<span style="font-family:&quot;font-size:medium;">.</span>
<h2>输入格式</h2>

<span style="font-family:&quot;font-size:medium;">The first line of input contains three integers&nbsp;</span>0 &lt; m &lt;= 1000000<span style="font-family:&quot;font-size:medium;">,&nbsp;</span>0 &lt;= n &lt;= 10<span style="font-family:&quot;font-size:medium;">, and&nbsp;</span>0 &lt; s<sub>0</sub>&nbsp;&lt; m<span style="font-family:&quot;font-size:medium;">. The next&nbsp;</span>n<span style="font-family:&quot;font-size:medium;">&nbsp;lines each contain two integers, a pair&nbsp;</span>0 &lt;= a<sub>i</sub>&nbsp;&lt;= 1000000000<span style="font-family:&quot;font-size:medium;">&nbsp;and&nbsp;</span>0 &lt;= b<sub>i</sub>&nbsp;&lt;= 1000000000<span style="font-family:&quot;font-size:medium;">.</span>
<h2>输出格式</h2>

<pre><span style="font-family:&quot;font-size:medium;">Output a single integer, the shortest number of moves needed to reach 0 starting from&nbsp;</span>s<sub>0</sub><span style="font-family:&quot;font-size:medium;">. If it is not possible to reach 0 in any number of moves, output&nbsp;</span>-1<span style="font-family:&quot;font-size:medium;">.</span></pre>
<h2>样例</h2>
<pre><code class="language-input1">5 2 1
2 1
3 1
</code></pre><pre><code class="language-output1">2
</code></pre>
