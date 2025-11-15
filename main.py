from matplotlib import pyplot as plt, animation as anim


class D1Q3():
    def __init__(this, iterations=10, number_of_elements=100, space_step=1, time_step=1, alpha=.5):
        this.n = number_of_elements
        this.rounds = iterations
        this.c = (0, 1, -1)
        this.w = (4/6, 1/6, 1/6)
        this.dx = space_step
        this.dt = time_step
        this.alpha = alpha

        this.elements = [[w for w in this.w]] + [[c for c in this.c]] * (this.n-1)
        this.temperatures = [sum(i) for i in this.elements]
        this.equilibriums = [[sum(i)*this.w[s] for s in range(0, 3)] for i in this.elements]
        this.omega = 2*this.dt/(2*this.alpha + this.dt)
    
    def iterate(this):
        this.collisions = [[((1-this.omega)*this.elements[i][j] + this.omega*this.equilibriums[i][j]) for j in range(0,3)] for i in range(this.n)]

        #streaming
        this.elements = [this.collisions[0]] + [[this.collisions[x][0], this.collisions[x-this.dx][1], this.collisions[x+this.dx if x < this.n-1 else this.n-1][2]] for x in range(1,this.n)]
        this.temperatures = [sum(i) for i in this.elements]
        this.equilibriums = [[sum(i)*this.w[s] for s in range(0, 3)] for i in this.elements]
        return this.temperatures
    
    def iterate100(this):
        for c in range(100):
            this.iterate()
        return this.temperatures
    
    def simulate(this):
        for r in range(1, this.rounds+1):
            this.iterate()
        return this.temperatures

# TESTING WITH PLOTS
test = D1Q3(1000,100,1,1,.25)
fig, ax = plt.subplots()

x = range(1, 101)
ax.set_title('Round 1')
ax.set_ylim([0,1])
ax.set_xlim([1, 100])
line, = ax.plot(x, test.iterate())

def animate(i):
    ax.set_title(f'Round {i}')
    line.set_ydata(test.iterate())
    return line,

a = anim.FuncAnimation(fig, animate, interval=10)
plt.show()