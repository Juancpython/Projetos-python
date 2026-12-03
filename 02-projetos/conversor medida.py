medida = float(input('Uma distância em metros: '))
dm = medida / 1
dam = medida / 10
hm = medida / 100
km = medida / 1000
cm = medida * 100
mm = medida * 1000

print('=-='*12)

print('A Medida de {}m corresponde a: \n{}km \n{}hm \n{:.0f}dam \n{:.0f}dm \n{:.0f}cm \n{:.0f}mm'.format(medida, km, hm, dam, dm, cm, mm))

print('=-='*12)
