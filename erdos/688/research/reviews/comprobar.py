"""Contrasta los documentos revisados y sus recibos sin extraer los archivos comprimidos."""
from pathlib import Path
from hashlib import sha256
import json
from zipfile import ZipFile

root = Path(__file__).resolve().parent
def exigir(ok,msg):
    if not ok:
        raise SystemExit(msg)
def validar(nombre,paquete,recibo,huella):
    base=root/nombre
    actual=root.parent/'packets'/paquete
    with ZipFile(base/'congelado.zip') as z:
        exigir(z.testzip() is None,nombre+' integridad')
        manifest=z.read('SHA256SUMS')
        exigir(sha256(manifest).hexdigest()==huella,nombre+' manifiesto')
        lines=manifest.decode().splitlines()
        names=[]
        for line in lines:
            value,path=line.split('  ',1)
            exigir(sha256(z.read(path)).hexdigest()==value,nombre+' '+path)
            names.append(path)
        exigir(sorted(names+['SHA256SUMS'])==sorted(z.namelist()),nombre+' inventario')
        exigir(huella in (base/'informe.md').read_text(),nombre+' dictamen')
        texto=(actual/'informe.md').read_text()
        omitir={3}
        if nombre=='arcos':
            omitir.add(4)
            texto=texto.split('## 7. Separación')[0]
        canon='\n'.join(l for i,l in enumerate(texto.splitlines(),1) if i not in omitir)+'\n'
        exigir(canon.encode()==z.read('paquete/informe.md'),nombre+' texto divergente')
        for filename in ['verificar.py','gate0_receipt.json']:
            exigir((actual/filename).read_bytes()==z.read('paquete/'+filename),nombre+' '+filename)
        if nombre=='plancontinuo':
            for key in ['certificado.json.xz','constants.json']:
                exigir((actual/key).read_bytes()==z.read('paquete/'+key),nombre+' tabla '+key)
        if nombre=='ventanasaltas':
            extra=root.parent/'packets'/'subgrupos'
            for file in ['informe.md','verificar.py','gate0_receipt.json']:
                exigir((extra/file).read_bytes()==z.read('subgrupos-'+file),nombre+' B-117 '+file)
            uno=json.loads(z.read('subgrupos-gate0_receipt.json'))
            dos=json.loads((base/'recibo_revisor_B117.json').read_text())
            for key in ['status','exit_code','stdout_sha256','script_sha256']:
                exigir(uno[key]==dos[key],nombre+' B-117 '+key)
            exigir(dos['status']=='pass' and dos['exit_code']==0,nombre+' B-117 resultado')
        if nombre=='mezclaalta':
            extra=root.parent/'packets'/'extaltura'
            for file in ['informe.md','verificar.py','gate0_receipt.json']:
                exigir((extra/file).read_bytes()==z.read('extaltura-'+file),nombre+' C-25 '+file)
            uno=json.loads(z.read('extaltura-gate0_receipt.json'))
            dos=json.loads((base/'recibo_extaltura.json').read_text())
            for key in ['status','exit_code','stdout_sha256','script_sha256']:
                exigir(uno[key]==dos[key],nombre+' C-25 '+key)
            exigir(dos['status']=='pass' and dos['exit_code']==0,nombre+' C-25 resultado')
        orig=json.loads(z.read('paquete/gate0_receipt.json'))
        otro=json.loads((base/recibo).read_text())
        for field in ['status','exit_code','stdout_sha256','script_sha256']:
            exigir(orig[field]==otro[field],nombre+' '+field)
        exigir(otro['status']=='pass' and otro['exit_code']==0,nombre+' resultado')
        print(nombre,len(lines),'archivos y salida idénticos',huella[:16])
validar('arcos','corto','receipt.json','282e2473b18d7f6c787cd668b8d1e5ea3ecafce6bcc4182acfa204110ce3a440')
validar('relacion','banda','recibo_revisor.json','4d07d2ca9159ebfa3c0689084f214e084c4c083e16c89c706b0669aa1f18bd31')
validar('c14','catorce','recibo_revision.json','79ef2037c8eefbbe5087c1cccfa73c7d9d9d20c0fad842bd4d793ff72cf68f41')
validar('cuadro','rectangulos','recibo_revisor.json','0b1e6385591517b6045c72b5f1f8df2cd3fddb6534ba3b9828e9cb32a6577d68')
validar('comun','comun','recibo_revisor.json','2cdd35d2503c23b868d9fb1ccfeca7c42058ea98b98d596668101322bc5d69ca')
validar('escalera','escalera','recibo_revisor.json','a4ceb088ff2ca65a2208ce2538b3b983a01a63e02d5b38d900c10c3949fcf857')
validar('ternas','colineales','recibo_revisor.json','9c002d5333350426c63057bf71fc5470d5f4a2baca5e1a6d338442015d19a2cc')
validar('capas','hexagonos','recibo_revisor.json','4980cb0eba5258e7b15c4f1d814f71ad4e050f0977d682788e20e6ef4ca97f87')
validar('retencion','adaptativa','recibo_revisor.json','468b7702125ecbc89c71180105a9715cf1d8543a4476ca6ca7aa088b583445c1')
validar('universo','universales','recibo_revisor.json','e2ae1199e8ff9d59856e6400f0064bc98cf7c5562ef84a06e0930a2ff0bad66d')
validar('predictiva','menus','recibo_revisor.json','6eaf8e672e1286512c7e8e8b51d16eb4d4fbcce791d649086037c58024a4a7d1')
validar('univalor','unica','recibo_revisor.json','d80e073ac39f2957c5b37eeb8d3c9009a16ca7dc5899a6bd8cd0b20e0051a178')
validar('direcciones','pasos','recibo_revisor.json','5549840fbf807823ddff009f37731949e17e3b785e2a7424ad6354714221f77f')
validar('lectura','orden','recibo_revisor.json','a1f0936faaad40fc475bcde58bcec0f7bd586c481d93a0996916d72349c59dbd')
validar('frontera','precios','recibo_revisor.json','b60d03431d46c16e85c6579bf4ce5220b30070cbcd5716486d574a82c18f8c3e')
validar('codificacion','secuencia','recibo_revisor.json','cdf9eeed15772202ac944a320bdef07fe295cf96df9ad502d64972c8be0f47a5')
validar('cuatro','adversario','recibo_revisor.json','c77b917f94e81e75e1343c6b34b3b169a226e30c5dab8a463f7be26ae4e2e8be')
validar('intervalosaltos','dilataciones','recibo_revisor.json','875f17c7af00a0639a045105c247fe9079e21e550c71b56441140c76884df9c5')
validar('densidades','aristasmixtas','recibo_revisor.json','c173c34c3ed5760d73021dfa1db8874e2b0bb0140055205240e5dc8845fdec1d')
validar('limiteparidad','frontera_centro','recibo_revisor.json','f0a4418d563795b5358a4075375e36e857a8ce2a828717f098f82e56e00a2c81')
validar('afuera','exterior','recibo.json','045e30a172b5c167dc03dfa1f4880d76336a590e1a3648ae9c612d4d0419134a')
validar('pesos','nivel','receipt_revisor.json','4b02d0b89de504f293c270c7b8b87a506573729515d3f5f5169b32b2873860ce')
validar('doblelibre','desplazados','recibo_revisor.json','5553ad90936e5bdf2c0b4a74531311fb3d2560b2721ae8eae546de578942210a')
validar('exponente','polimath','recibo_revisor.json','c5dcbfb6a7c026b84e78d99a0facdea989ba96ab0b9adad757bd83979d97d9c4')
validar('inverso','paseos','recibo_revisor.json','927d5690b2d239ef60b744a6f7b27040b83f0d6bdfeda21cb050e060980937fb')
validar('disjuntas','intercaladas','recibo_revisor.json','c1a5408300308d1e81b7c8a59439dd822586874c0fafc45cb691322ce3ab64f6')
validar('exteriorlejano','cribasigno','recibo_revisor.json','e503ba055225d994116ac9807c6c44dbafb85693ab11e78bef46844631be2c6f')
validar('ventanaext','extproximo','recibo.json','71b6ed38e70286cc081a7989323a2e9cb408465a4486a57b4a393fb1d3cb7685')
validar('mezclaalta','ordenexterior','recibo_paquete.json','c4121dac251471b494e6f3953c44f7301b5244d9fae5310fcbf41d49eb4f66fb')
validar('azarfinal','huecosaltos','recibo_revisor.json','4303f75178b2fc6cfc34374125758dfeb52bf72035e4110749c4d22c389642e0')
validar('especiales','modulosaltos','receipt.json','103ab7716bbe9ec4a01810c8e434d8f24820fea9cbcd48cc5ac65b0d1ec12e98')
validar('rigidezconjunta','holgura','recibo_revisor.json','4a0472cea65a86df4d353d1b13077321e72dc88e567139659f464e1c7e2b6793')
validar('perfilnuevo','perfil','recibo_revisor.json','c06fa2876bcded3871e66e33b4133f6504e217d05bd6aa5d697152a077eec918')
validar('plancontinuo','fraccional','receipt_revisor.json','ac8b97e88adb3a89e9fbd1cda30be49bb15c8788f89780c6497482896750998d')
validar('cortecritico','transicion','recibo_revisor.json','d448ea4a0677f414eb0a1497ba7777951606232d09854058b643116f6e841686')
validar('truncacion','aristascoste','recibo_revisor.json','56a932f6802d1a8319188b5a6ca8f3ef9521bd6c81478eedc116c7d8f92de354')
validar('separadores','ciclosprimos','recibo_revisor.json','c5a6b1a47af492a4862c27bf99e97d195ceb8dc11312fb539fe70bcfe86ea341')
validar('ventanasaltas','todosaltos','recibo_revisor.json','9b08ae3eca1832a412a790d608833800b53f4a19df4c3bf7262fb7bca6f61e19')
validar('primosextensos','tramoancho','recibo_revisor.json','4c8c54800acff3fe4ddcfa2bcf4706eca9832452892d95194d2b0348c2c189c6')
validar('reciclado','reparar','recibo_revisor.json','9de5f4b6acab51f16b0ac0f54332fb6c4e11a3b00bf52a978e82c05b3ab9c75d')
validar('muestreodenso','muestra','recibo_revisor.json','982f77d008922e7d338ca649e9806943628e9a1e47a4f07537fa75a0bb070368')
validar('dosporprimo','doblereparacion','recibo_revisor.json','53ad32e19bde535130d8524693ad6891eb8fe85683961b3a43b5334917b6e596')
validar('curvaborde','estricta','receipt_revisor.json','1763ce81f266304ccef111017e4341f52b2ea3b3497b624e940e8b174fea4e2d')
validar('sumasaltas','triplesinducidos','recibo_revisor.json','db14c8c0febc4e37fd9631f64b8ec458fe8012814670227d19d8edc2ea51dbc0')
validar('proporcion','restar','recibo_revisor.json','401038513d12137f66566abdf07b8a9c4bbe377ac07ca940aa4dd3fdf4c0b70b')
validar('listascompletas','todoslistas','recibo_revisor.json','9d2b6e4bb76ccc4f97eb9ed8c6752c02b6ee6bd2e630b79983af47b33fec7f68')
validar('listaentera','residuoexacto','recibo_revisor.json','bfc58f2f88dc32cfbf12d5087d604c3ca765d3ca1b9644cf91d93e4a09ac5ebf')
validar('tipouno','franjadiv','recibo_revisor.json','01f34897c309c6d50361ee92527e73997a3d426d36e2baee42a675a759a916e2')
validar('dilatacioncomun','centrodil','recibo_revisor.json','0adf3d53a276641fc628d0d7e39e8beb625784672633ab646c7ba585423eda44')
validar('fibraslibres','medidafilas','recibo_revisor.json','df5a9b2f8008489d1026d8ed782a3a97ab2c95c9d4c6374c360601372413b69e')
validar('reservacritica','listacritica','recibo_revisor.json','b27f09416117876c192f02f624d9622936db59dfe7604935531ba618759acf49')
validar('altura_directa','alturaoptima','recibo_revisor.json','492b090136f6c46755e70635e64b452a5f92aa50bf7e1266e032e2a4b8ff83d4')
