R=[('hi đrô','hydro'),('ô xy','ô-xy'),('mê tan','mê-tan'),('mi li mét','mm'),('ki lô mét','km'),('xăng ti mét','cm'),('ki lô oát','kW'),('ki lô gam','kg'),('tua bin','tua-bin'),('hê li','heli'),('ni ken','niken'),('ti tan','titan'),('pít tông','pít-tông'),('mô tơ','mô-tơ'),('Na sa','NASA'),('e rờ ét hai mươi lăm','RS-25'),('ép một','F-1'),('I lon Mátx','Elon Musk'),('Ráp to','Raptor'),('Ru dơ pho','Rutherford'),('Sờ ta síp','Starship'),('Phan cần chín','Falcon 9'),('Phan cần một','Falcon 1'),('Phan cần','Falcon'),('Sa tơn năm','Saturn V'),('A pô lô','Apollo'),('ni tơ','nitơ'),('ni ô bi','niobi'),('e rô spai','aerospike')]
def subs(_L):
    def s(x):
        for a,b in R:x=x.replace(a,b).replace(a[0].upper()+a[1:],b[0].upper()+b[1:])
        return x
    return [(i,t,s(u or t)) for i,t,u in _L]
