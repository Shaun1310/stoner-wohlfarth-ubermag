import micromagneticmodel as mm
import discretisedfield as df
import micromagneticdata as md
import numpy as np

# System Mesh and Bounding Box Setup
region = df.Region(p1=(-10e-9, -10e-9, -10e-9), p2=(10e-9, 10e-9, 10e-9))
mesh = df.Mesh(region=region, cell=(1e-9, 1e-9, 1e-9))

system = mm.System(name='SW_practical')
system.energy = (mm.Exchange(A=1.1e-11)
                + mm.Demag()
                + mm.UniaxialAnisotropy(K=0.6e6, u=(1, 0, 0)))
system.dynamics = mm.Damping(alpha=0.5)

# Geometry Parameters (Ellipsoidal Spheroid)
Msat = 8e5
a = 9e-9
b = c = 3e-9

def M_sat(pos):
    x, y, z = pos
    if (x/a)**2 + (y/b)**2 + (z/c)**2 <= 1:
        return Msat
    else:
        return 0

# Initializing Magnetization & K3D Visualization Check
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
system.m.norm.k3d.nonzero()

# Angle 0 Degrees Sweep
Hmin = (10/mm.consts.mu0, 0, 0)
Hmax = (-10/mm.consts.mu0, 0, 0)
n = 101

import oommfc as oc
hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("0.csv")

# Angle 10 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(10))/mm.consts.mu0, 10*np.sin(np.deg2rad(10))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(10))/mm.consts.mu0, -10*np.sin(np.deg2rad(10))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("10.csv")

# Angle 20 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(20))/mm.consts.mu0, 10*np.sin(np.deg2rad(20))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(20))/mm.consts.mu0, -10*np.sin(np.deg2rad(20))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("20.csv")

# Angle 30 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(30))/mm.consts.mu0, 10*np.sin(np.deg2rad(30))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(30))/mm.consts.mu0, -10*np.sin(np.deg2rad(30))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("30.csv")

# Angle 40 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(40))/mm.consts.mu0, 10*np.sin(np.deg2rad(40))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(40))/mm.consts.mu0, -10*np.sin(np.deg2rad(40))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("40.csv")

# Angle 50 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(50))/mm.consts.mu0, 10*np.sin(np.deg2rad(50))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(50))/mm.consts.mu0, -10*np.sin(np.deg2rad(50))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("50.csv")

# Angle 60 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(60))/mm.consts.mu0, 10*np.sin(np.deg2rad(60))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(60))/mm.consts.mu0, -10*np.sin(np.deg2rad(60))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("60.csv")

# Angle 70 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(70))/mm.consts.mu0, 10*np.sin(np.deg2rad(70))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(70))/mm.consts.mu0, -10*np.sin(np.deg2rad(70))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("70.csv")

# Angle 80 Degrees Sweep
system.m = df.Field(mesh, nvdim=3, value=(1,0,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(80))/mm.consts.mu0, 10*np.sin(np.deg2rad(80))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(80))/mm.consts.mu0, -10*np.sin(np.deg2rad(80))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='Bx_hysteresis', y=['mx'])
system.table.data.to_csv("80.csv")

# Angle 90 Degrees Sweep (Hard Axis Setup)
system.m = df.Field(mesh, nvdim=3, value=(0,1,0), norm=M_sat, valid="norm")
Hmin = (10*np.cos(np.deg2rad(90))/mm.consts.mu0, 10*np.sin(np.deg2rad(90))/mm.consts.mu0, 0)
Hmax = (-10*np.cos(np.deg2rad(90))/mm.consts.mu0, -10*np.sin(np.deg2rad(90))/mm.consts.mu0, 0)
n = 1001

hd = oc.HysteresisDriver()
hd.drive(system, Hmin=Hmin, Hmax=Hmax, n=n, verbose=2)
system.table.mpl(x='By_hysteresis', y=['my'])
system.table.data.to_csv("90.csv")
